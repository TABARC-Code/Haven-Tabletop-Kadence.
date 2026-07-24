# Updating safely

## Routine

1. Read the update notes.
2. Make a full backup.
3. Apply the update on staging.
4. Clear caches.
5. Test homepage, navigation, event discovery, profiles, shop and advert exclusions.
6. Check the mobile layout and browser console.
7. Update production only after staging passes.

Kadence parent-theme updates should not overwrite Haven customisations because those changes live in the child theme. Never copy modified Haven files into the parent theme.

## Child-theme releases

Upload the new Haven ZIP through **Appearance → Themes → Add New → Upload Theme**. WordPress may ask whether to replace the existing version. Confirm only after backing up.

If a release changes templates or advertising rules, review the matching documentation before deploying.

## Rollback

Keep the previous child-theme ZIP. If a release fails:

1. Put the site into maintenance mode if necessary.
2. Restore the previous theme version or the staging backup.
3. Clear every cache.
4. Record the error, PHP version, WordPress version and steps that produced it.

Rollback is a normal engineering tool, not a confession.

