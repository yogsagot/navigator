# Kubernetes

The Kubernetes plugin opens the files inside your pods' containers in a panel, the way Navigator opens a Docker
container's: browse, view and edit them, and copy files in and out with `F5`. It also opens a shell in a container.
It runs `kubectl` for every step, so `kubectl` must be installed and set up for your cluster (`kubectl get pods`
works).

## Opening a pod

`Utilities > Link > Kubernetes pod...` (or *Kubernetes pod...* under *Link* in the `Alt+F1`/`Alt+F2` box) opens a
link manager. Below your saved links it lists every running container in the current context's pods, as
`namespace/pod/container`; choose one and *Connect*. `Ctrl+R` reads the list again. *New* keeps the one chosen as a
saved link.

From the command line: `nav k8s://CONTEXT/NAMESPACE/POD/CONTAINER/path`, or `nav k8s:///default/` for the current
context's `default` namespace.

## What is shown

The first three levels are the cluster's:

| Where | What is listed |
|---|---|
| The root | The context's namespaces |
| A namespace | Its pods, each with when it started. A pod that is not running is listed, and entering it says why |
| A pod | Its containers |
| A container | Its files, from `/` |

Inside a container everything works as in a Docker container: viewing, editing, copying in and out, making
directories, renaming, deleting, attributes, links. Namespaces, pods and containers themselves cannot be changed
from here, and a file cannot be moved from one container to another in one step (it is copied and the original
deleted instead).

A container needs a shell (`sh`) and the usual tools (`ls`, `stat`, `cat`) for its files to be read. A distroless
container has none, which Navigator says.

## A shell in a container

`Utilities > Remote shell > Kubernetes pod...` picks a container in the same link manager and opens a shell there
(`kubectl exec -it`), in the directory chosen, with `bash` when the container has it. The window closes when you
leave the shell; it stays open when `kubectl` itself failed, so you can read why.

## Contexts

The context is the address's host: `k8s://prod/...` uses `kubectl`'s context `prod`, and an empty one
(`k8s:///...`) the current context. A context name with colons or slashes, such as an EKS cluster's, is written
encoded in the address.
