# DevSecOps Workflow Test Target

A small Flask fixture used to exercise the reusable security gates from [DevSecOps](https://github.com/venkatvellapalem/DevSecOps).

The application includes an intentionally unsafe code path so the workflow can demonstrate detection and failure behavior. It is a test fixture and should remain isolated from production systems.

## Repository structure

| Path | Purpose |
| --- | --- |
| `.github/workflows/security.yml` | Shared security workflow caller |
| `app.py` | Flask test fixture |
| `requirements.txt` | Fixture dependencies |
| `Dockerfile` | Container build input |

## Workflow

Pushes and pull requests invoke `security-gates.yml@v1` from the shared repository. The caller supplies the Dockerfile, build context, source path, dependency file, and image name.

Review [Actions](https://github.com/venkatvellapalem/devsecops-target-test/actions) for execution results and the [shared workflow](https://github.com/venkatvellapalem/DevSecOps/blob/main/.github/workflows/security-gates.yml) for scanner configuration.

## Related documentation

- [Security pipeline overview](https://github.com/venkatvellapalem/DevSecOps)
- [Workflow adoption guide](https://github.com/venkatvellapalem/DevSecOps/blob/main/docs/USE-IT-ON-YOUR-REPO.md)

Expected failures help verify gate behavior. They do not represent a deployable application or an exhaustive test of every scanner.
