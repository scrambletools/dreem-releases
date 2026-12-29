# Stores

Publishing a release here runs `.github/workflows/stores.yml`, which sends it on:

| Store | What is sent | How |
|---|---|---|
| winget | manifests of `ScrambleTools.dreem` for the release's MSI | `winget.py` fills in `winget/`, and Microsoft's `wingetcreate` opens a pull request in `microsoft/winget-pkgs` |
| Microsoft Store | the MSI's address on dreem.run, and what's new | `microsoft_store.py`, with Microsoft's submission API for MSI and EXE apps |
| Mac App Store | the build dreem's own repository uploaded for the version, and what's new | `app_store.py`, with the App Store Connect API |

Each store then does its own checks. A store that is not set up is passed over with a notice,
and does not hold up the others. A store's first version is always sent by a person.

The Microsoft Store takes a package only from an address that gives the file itself, which a
GitHub release's does not. So `scripts/build-site.sh` puts the MSIs of the five latest releases
on dreem.run, as `https://dreem.run/downloads/VERSION/dreem-VERSION-x86_64.msi`. Never replace
a published release's MSI: the Store and winget both hold its checksum.

What's new is the release's notes, whole where they fit. Otherwise it is the first sentence of
as many entries as fit, with a link to the rest.

To see what would be sent without sending it, or to send a release again after a failure:

```sh
gh workflow run stores.yml -f tag=v0.6.0
gh workflow run stores.yml -f tag=v0.6.0 -f store=winget -f submit=true
```

## Setting up

Secrets go in this repository's environment `release`, and variables in the repository or in
that environment.

**winget** needs the secret `WINGET_TOKEN`, a classic GitHub token with only the scope
`public_repo`: winget-pkgs takes no pull requests from fine-grained ones. The pull requests
come from the token's account. Send the first version by hand with the second command above.

**Microsoft Store**

1. In [Partner Center](https://partner.microsoft.com/dashboard) reserve the name dreem as an
   MSI or EXE app and make its first submission: the MSI's address above, the listing with its
   logo and screenshots, the category and the age rating.
2. Under Account settings, Users, Microsoft Entra applications, add an application with the
   role Manager, and make a key for it.
3. Set the variables `MSSTORE_TENANT_ID`, `MSSTORE_CLIENT_ID`, `MSSTORE_SELLER_ID` and
   `MSSTORE_PRODUCT_ID`, and the secret `MSSTORE_CLIENT_SECRET`, the key. A key lasts two years
   at most.

**Mac App Store**

1. Set up the app and its uploads as `docs/APP-STORE.md` in dreem's own repository says, and
   submit its first version in App Store Connect.
2. Set the variables `APP_STORE_API_KEY_ID` and `APPLE_API_ISSUER`, and the secret
   `APP_STORE_API_KEY`, the .p8 file of a key with the role App Manager.
