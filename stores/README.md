# Stores

Publishing a release here runs `.github/workflows/stores.yml`, which prepares it for each store
and stops there. **Nothing goes to a store's review or to the public without the owner's approval
of that version**, which is each step in the last column:

| Store | Prepared by itself | After the owner's approval |
|---|---|---|
| winget | manifests of `ScrambleTools.dreem` for the release's MSI (`winget.py` fills in `winget/`), as an artifact | running the workflow with `publish`, which opens the pull request in `microsoft/winget-pkgs`; it can merge without another stop |
| Microsoft Store | the draft of the update, with the MSI's address on dreem.run and what's new (`microsoft_store.py`) | running the workflow with `publish`, which submits the draft; the Store publishes it once it passes certification |
| Mac App Store | the version, with the build dreem's own repository uploaded and what's new, not submitted (`app_store.py`) | running the workflow with `submit`, which sends it to Apple's review; then, once Apple has approved it and the owner says so again, Release this version in App Store Connect |

A store that is not set up is passed over with a notice, and does not hold up the others. A
store's first version is always sent by hand.

The Microsoft Store takes a package only from an address that gives the file itself, which a
GitHub release's does not. So `scripts/build-site.sh` puts the MSIs of the five latest releases
on dreem.run, as `https://dreem.run/downloads/VERSION/dreem-VERSION-x86_64.msi`. Never replace
a published release's MSI: the Store and winget both hold its checksum.

What's new is the release's notes, whole where they fit. Otherwise it is the first sentence of
as many entries as fit, with a link to the rest.

```sh
# Only look at what would be sent.
gh workflow run stores.yml -f tag=v0.6.0
# Prepare it again, such as after a failure.
gh workflow run stores.yml -f tag=v0.6.0 -f action=prepare
# Send it to Apple's review, once its owner has approved that.
gh workflow run stores.yml -f tag=v0.6.0 -f store=app-store -f action=submit
# Publish it, once its owner has approved this version for this store.
gh workflow run stores.yml -f tag=v0.6.0 -f store=winget -f action=publish
```

## Setting up

Secrets go in this repository's environment `release`, and variables in the repository or in
that environment.

**winget** needs the secret `WINGET_TOKEN`, a classic GitHub token with only the scope
`public_repo`: winget-pkgs takes no pull requests from fine-grained ones. The pull requests
come from the token's account. The first version is published the same way as later ones.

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
