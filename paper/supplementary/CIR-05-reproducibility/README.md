# CIR-05 indexed-task census reproduction

The included JSON records a descriptive census of the source index pinned below. It is not a census of all work considered or started.

To rebuild it, retrieve `jobs/index.yaml` from [CentralInfraCore/cic-factory at commit 4c0f4763c92ec74353e8eaa75cf6883f7b2b6946](https://github.com/CentralInfraCore/cic-factory/blob/4c0f4763c92ec74353e8eaa75cf6883f7b2b6946/jobs/index.yaml), save it beside `rebuild_census.py` as `jobs-index.yaml`, then run `python3 rebuild_census.py` (Python 3 and PyYAML required). The script checks the Git blob before counting records. It does not execute Factory jobs or replay historical work. The script has not been run as part of this manuscript update.
