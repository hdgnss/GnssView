# Linux Distribution Guide (Fedora COPR & Ubuntu PPA)

GnssView ships native source packaging for both RPM-based and DEB-based distributions:

- **Fedora / RHEL (COPR & Fedora Packaging)**: `packaging/linux/gnssview.spec` + `.packit.yaml`
- **Ubuntu / Debian (Launchpad PPA & Debian Mentors)**: `packaging/linux/debian/` + `.github/workflows/ppa-publish.yml`

---

## 1. Fedora COPR (Automated via Packit)

### One-Time Setup
1. Register a Fedora Account System (FAS) account at <https://accounts.fedoraproject.org>.
2. Sign in to <https://copr.fedorainfracloud.org> and create a project named `gnssview` under your FAS username (if your FAS username is not `hdgnss`, update `owner:` in `.packit.yaml`).
   - Enable **AppStream metadata** in the COPR project settings so GNOME Software displays icons, screenshots, and release notes.
3. Install the **Packit-as-a-Service** GitHub App (<https://github.com/apps/packit-as-a-service>) on `hdgnss/GnssView`.

### Automated Release Flow
- Every time a new GitHub Release (e.g. `V0.1.9`) is published, Packit automatically generates an SRPM from `packaging/linux/gnssview.spec` and builds signed RPMs for all supported Fedora releases (`fedora-all`).
- Pull requests automatically trigger a `fedora-latest` COPR build check.

### User Installation
```bash
sudo dnf copr enable hdgnss/gnssview
sudo dnf install gnssview
```

---

## 2. Ubuntu PPA (Automated via GitHub Actions)

### One-Time Setup
1. Register a Launchpad account at <https://launchpad.net> and upload your GPG public key (`gpg --keyserver keyserver.ubuntu.com --send-keys <KEY_ID>`).
2. Create a PPA named `gnssview` (e.g. `ppa:hdgnss/gnssview`).
3. Add the following GitHub Repository Secrets in `hdgnss/GnssView` -> **Settings -> Secrets and variables -> Actions**:
   - `PPA_TARGET`: e.g. `ppa:hdgnss/gnssview`
   - `PPA_GPG_PRIVATE_KEY`: ASCII-armored GPG private key (`gpg --armor --export-secret-keys <KEY_ID>`)
   - `PPA_GPG_PASSPHRASE`: GPG key passphrase (leave unset if the dedicated CI signing key has no passphrase)

### Automated Release Flow
- Publishing a GitHub Release automatically triggers `.github/workflows/ppa-publish.yml`, which builds and signs the Debian source package and uploads it to Launchpad via `dput`.
- You can also run the workflow manually via **Actions -> Ubuntu PPA Publish -> Run workflow** to publish for multiple Ubuntu series (e.g. `noble plucky`).

### User Installation
```bash
sudo add-apt-repository ppa:hdgnss/gnssview
sudo apt update
sudo apt install gnssview
```

---

## 3. Local Verification Commands

### Test Fedora `.spec` build locally
```bash
RPM_TOP=$(mktemp -d)
mkdir -p "$RPM_TOP"/{BUILD,BUILDROOT,RPMS,SOURCES,SPECS,SRPMS}
git archive --format=tar.gz --prefix=GnssView-0.1.8/ -o "$RPM_TOP/SOURCES/GnssView-0.1.8.tar.gz" HEAD
cp packaging/linux/gnssview.spec "$RPM_TOP/SPECS/"
rpmbuild --define "_topdir $RPM_TOP" -ba "$RPM_TOP/SPECS/gnssview.spec"
```
