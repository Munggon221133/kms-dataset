---
title: Rotating and Retaining Node Logs
content_type: concept
weight: 75
---

<!-- overview -->

Logs from system components and containers accumulate on every node. This page
describes how to keep log volume under control with rotation, how to size
retention, and how to check that rotation works.

<!-- body -->

## Where the logs are

On machines that run systemd, the `kubelet` and the container runtime write to
journald. On other machines they write `.log` files in the `/var/log`
directory. System components that run inside containers always write `.log`
files in the `/var/log` directory, bypassing the default logging mechanism.

Container logs are a separate set of files. The container runtime writes them
below `/var/log/pods`, and symbolic links to them are kept below
`/var/log/containers`.

## Why rotation matters

A node that runs out of disk space starts to evict Pods, and the `kubelet` can
become unable to write its own state. Logs are one of the most common causes of
a full disk on long lived nodes. Rotation limits the size of each file and
removes the oldest ones.

## Rotate component logs with logrotate

For `.log` files written by system components, a `logrotate` rule gives you
control over frequency, size and retention. Create a file such as
`/etc/logrotate.d/kubernetes-components`:

```
/var/log/kube-*.log {
    daily
    rotate 7
    maxsize 200M
    missingok
    notifempty
    compress
    delaycompress
    copytruncate
}
```

The options have the following effect:

* `daily` and `maxsize` rotate a file once per day, or earlier when it grows
  past the given size.
* `rotate 7` keeps seven rotated files.
* `compress` and `delaycompress` compress each archive on the cycle after it
  was rotated.
* `copytruncate` allows rotation of a file that the process keeps open, at the
  cost of possibly losing a few lines written during the copy.

## Limit the size of container logs

The `kubelet` can rotate container logs itself. Set the limits in the
`kubelet` configuration file:

```yaml
apiVersion: kubelet.config.k8s.io/v1beta1
kind: KubeletConfiguration
containerLogMaxSize: 50Mi
containerLogMaxFiles: 5
```

With these values each container keeps at most five files of 50 MiB each, so
the log storage of a single container is bounded at about 250 MiB.

## Estimate the space you need

To size the log volume of a node, multiply the per-container limit by the
maximum number of containers you expect, and add the space for component
logs. For a node that runs 110 Pods with one container each and the settings
above, the container log budget is roughly 27 GiB. Place `/var/log` on its own
volume if you cannot afford that on the root filesystem.

## Check that rotation works

Run the rotation in debug mode, which shows what would happen without
changing any files:

```shell
sudo logrotate --debug /etc/logrotate.d/kubernetes-components
```

Then check the disk use of the log directories:

```shell
sudo du -sh /var/log/* | sort -h | tail -n 10
```

If you use journald, set a size limit too:

```shell
sudo journalctl --disk-usage
sudo journalctl --vacuum-size=500M
```

## Ship logs off the node

Rotation removes old files, so forward logs to a central backend if you need
to keep history. A node level agent that reads the log files and sends them
to a backend is the usual pattern. Make sure the agent tracks file offsets so
that it does not lose or duplicate lines when a file is rotated.

## Troubleshoot

* **Files are not rotated.** Run `logrotate --debug` and read the output. Check
  that the glob pattern matches the actual file names.
* **Disk usage does not shrink after rotation.** A process may still hold a
  deleted file open. List such files with `sudo lsof +L1`.
* **Lines are missing from a rotated file.** The rule may use `copytruncate`.
  Switch to a rule that signals the process to reopen its log file, if the
  component supports it.

## {{% heading "whatsnext" %}}

* Read about logging architecture in Kubernetes.
* Learn about system logs and their verbosity levels.
* Learn how to debug a node that reports disk pressure.
