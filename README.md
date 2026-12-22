<div align="center">

# DevSecOps Test Target

A deliberately unsafe Flask app that proves the DevSecOps security gates catch problems.

[![Last commit](https://img.shields.io/github/last-commit/venkatvellapalem/devsecops-target-test?style=flat-square&color=2463EB)](https://github.com/venkatvellapalem/devsecops-target-test/commits/master)

![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white) ![Flask](https://img.shields.io/badge/Flask-3A7C89?style=flat-square&logo=flask&logoColor=white) ![Docker](https://img.shields.io/badge/Docker-1D7FC4?style=flat-square&logo=docker&logoColor=white) ![GitHub Actions](https://img.shields.io/badge/GitHub%20Actions-2088FF?style=flat-square&logo=githubactions&logoColor=white)

<a href="https://github.com/venkatvellapalem/DevSecOps"><img src="https://img.shields.io/badge/Main%20project-2463EB?style=for-the-badge" alt="Main project" height="28"></a>
<a href="https://github.com/venkatvellapalem/devsecops-target-test/actions"><img src="https://img.shields.io/badge/Workflow%20runs-14243D?style=for-the-badge" alt="Workflow runs" height="28"></a>

</div>

> [!WARNING]
> This app is vulnerable on purpose. Its checks are meant to fail. Do not deploy it.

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
