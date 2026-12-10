"""Encrypt and Decrypt over a panel's tagged files, through the file manager's own machinery.

What was the file manager's ``encrypt_files`` and ``decrypt_files`` until encryption became this
plugin: the same boxes and questions, through the ``Manager``'s public operation helpers -- the
progress box (``run_in_box``), the overwrite question (``ask_over_targets``), the plugins' veto
(``writes_allowed``), *As root* (``again_as_root``), the untagging and the reloading
(``untag_done``, ``reload_landing``), the errors (``say_errors``) -- so it behaves as Checksums and
Convert text do.
"""

from __future__ import annotations

import asyncio
from typing import Any

from navkit.hooks import HOOKS
from navkit.i18n import tr, tr_n
from navml.widgets.dialog.dialog import Dialog

from navigator.lib.plugins.hooks import told_writes

from navigator_plugin_encryption.settings import settings


def reasons(errors: list[tuple[str, str]]) -> list[tuple[str, str]]:
    """*errors* with the model's own reasons translated."""
    from navigator_plugin_encryption import encrypt

    said = {
        encrypt.BAD_PASSPHRASE: tr("wrong passphrase"),
        encrypt.NO_IDENTITY: tr("no age identity file: set one in Options > Settings > Encryption"),
        encrypt.NO_SECRET_KEY: tr("no secret key for it"),
    }
    return [(name, said.get(reason, reason)) for name, reason in errors]


async def encrypt_files(manager: Any, panel: Any) -> None:
    """File > Encoding > Encryption > Encrypt: the tagged files -- or the cursor's --
    a tagged directory's to the bottom, each encrypted beside itself by gpg
    or age, streamed through their drives on a thread.

    Targets already there are asked about first, in one question.  *Delete
    originals* removes each source whose encrypted copy was written in full;
    Esc in the box stops it, leaving no half-written file.  The entries done
    are untagged and the panels read again.
    """
    from navigator.lib.system.job import Stopped

    from navigator_plugin_encryption import encrypt
    from navigator_plugin_encryption.encrypt_dialog import EncryptDialog

    app = manager.application
    entries = manager.selection(panel)
    if app is None or not entries:
        return
    answer = await EncryptDialog().execute(app)
    if answer is None:
        return
    kept = {key: answer[key] for key in ("tool", "method", "armor", "delete_originals")}
    if answer["method"] == "recipients":
        kept["recipients"] = " ".join(answer["recipients"])
    manager.keep_section(settings().name, kept, app)
    options = encrypt.Options(tool=answer["tool"], method=answer["method"], passphrase=answer["passphrase"],
                              recipients=answer["recipients"], armor=answer["armor"])
    sources = [panel.entry_location(entry) for entry in entries]
    job = encrypt.EncryptJob()
    title = tr("Encrypting")
    try:
        def gather() -> tuple[list[Any], int]:
            plans = encrypt.plan_encrypt(sources, options, job)
            return plans, encrypt.existing_targets(plans)

        plans, there = await manager.run_in_box(gather, job, title)
        if there and not await manager.ask_over_targets(there):
            return
        if not await manager.writes_allowed([plan.target for plan in plans], "encrypt"):
            return
        done = await manager.run_in_box(lambda: encrypt.encrypt(plans, options, job), job, title)

        async def as_root(refused: list[Any]) -> None:
            # The files the disk refused, encrypted again through the root helper.
            job.as_root = True
            again = [job.refused_plans[location] for location, _, _ in refused]
            done.extend(await manager.run_in_box(lambda: encrypt.encrypt(again, options, job), job, title))

        await manager.again_as_root(job, tr("Encrypt them as root?"), as_root)
        if answer["delete_originals"] and done:
            # An erase like any other: a plugin may refuse it, and is told.
            asked = await HOOKS.before("file.erase", sources=[plan.source for plan in done], trash=False)
            if asked.vetoed:
                manager.say_refused(asked, tr("Erase"))
            else:
                removed = await manager.run_in_box(lambda: encrypt.remove_originals(done, job), job, title)
                HOOKS.fire("file.erase", sources=[plan.source for plan in done], trash=False,
                           done=[plan.source for plan in removed], undo=False)
    except Stopped:
        return
    finally:
        told_writes(list(job.written), "encrypt")
        manager.reload_landing(job.written[0] if job.written else None)
    manager.untag_done(panel, entries, sources, job.errors)
    if job.errors:
        await manager.say_errors(
            reasons(job.errors),
            tr_n("{n} file could not be encrypted:", "{n} files could not be encrypted:", len(job.errors)))


async def decrypt_files(manager: Any, panel: Any) -> None:
    """File > Encoding > Encryption > Decrypt: the tagged encrypted files -- or the
    cursor's, a tagged directory's ``.gpg``/``.asc``/``.age`` files -- each
    decrypted beside itself, without its ending.

    Each file is tried without a passphrase first (a public-key file's key
    may be unlocked in gpg's agent already, an age file's identity is a
    file); those that wanted one are tried again with the one asked then,
    three times at most.  The encrypted files are kept.
    """
    from navigator.lib.system.job import Stopped
    from navigator.widgets.drives.password_dialog import PasswordDialog

    from navigator_plugin_encryption import encrypt

    app = manager.application
    entries = manager.selection(panel)
    if app is None or not entries:
        return
    identities = settings().age_identities.split() or encrypt.default_identities()
    options = encrypt.Options(identities=identities)
    sources = [panel.entry_location(entry) for entry in entries]
    job = encrypt.EncryptJob()
    title = tr("Decrypting")
    try:
        def gather() -> tuple[list[Any], int]:
            plans = encrypt.plan_decrypt(sources, job)
            return plans, encrypt.existing_targets(plans)

        plans, there = await manager.run_in_box(gather, job, title)
        if not plans and not job.errors:
            await Dialog(title=tr("Error"), prompt=tr("No encrypted file is tagged or at the cursor"),
                         buttons="ok").execute(app)
            return
        if there and not await manager.ask_over_targets(there):
            return
        if not await manager.writes_allowed([plan.target for plan in plans], "decrypt"):
            return
        await manager.run_in_box(lambda: encrypt.decrypt(plans, options, job), job, title)
        pending = list(job.needs_passphrase)

        async def as_root(refused: list[Any]) -> None:
            # Refused on the disk -- the head unread, or the write -- planned
            # and decrypted again through the root helper; what then wants a
            # passphrase joins those that did already.
            job.as_root = True
            unread = [location for location, _, _ in refused if job.refused_plans[location] is None]
            again = [job.refused_plans[location] for location, _, _ in refused
                     if job.refused_plans[location] is not None]
            if unread:
                again += await manager.run_in_box(lambda: encrypt.plan_decrypt(unread, job), job, title)
            await manager.run_in_box(lambda: encrypt.decrypt(again, options, job), job, title)
            pending.extend(job.needs_passphrase)

        await manager.again_as_root(job, tr("Decrypt them as root?"), as_root, keep=True)
        tries = 0
        while pending and tries < 3:
            if tries:
                prompt = tr("The passphrase is wrong. Type it again:")
            else:
                prompt = tr_n("{n} file needs a passphrase:", "{n} files need a passphrase:", len(pending))
            box = PasswordDialog(prompt=prompt, title=tr("Passphrase"))
            # After construction: the markup's label gives way to an assignment, not to a keyword.
            box.entry.label_text = tr("~P~assphrase")
            reply = await box.execute(app)
            if reply is None:
                pending = []
                break
            options.passphrase = reply[0]
            again = pending
            await manager.run_in_box(lambda: encrypt.decrypt(again, options, job), job, title)
            pending = job.bad_passphrase
            tries += 1
        job.errors.extend((str(plan.source), encrypt.BAD_PASSPHRASE) for plan in pending)
    except Stopped:
        return
    finally:
        options.passphrase = None
        if job.as_root:
            from navigator.lib.system.elevate import ELEVATION

            await asyncio.to_thread(ELEVATION.release)
        told_writes(list(job.written), "decrypt")
        manager.reload_landing(job.written[0] if job.written else None)
    manager.untag_done(panel, entries, sources, job.errors)
    if job.errors:
        await manager.say_errors(
            reasons(job.errors),
            tr_n("{n} file could not be decrypted:", "{n} files could not be decrypted:", len(job.errors)))
