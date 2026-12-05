# PHP and Laravel image optimization

PHP and Laravel applications cannot generally use the Go video's `scratch` approach. A production PHP application needs a compatible PHP runtime, required extensions, shared libraries, Composer-installed dependencies, and framework files. The optimization goal is to remove build-only tooling while keeping all runtime requirements intact.

## Inspect first

- Identify the PHP version and SAPI used in production (CLI, PHP-FPM, or another runtime).
- Read `composer.json` and the committed `composer.lock`.
- List required PHP extensions and the native libraries they depend on.
- Identify frontend build steps (Vite, Mix, or another bundler) and generated output such as `public/build`.
- Identify runtime framework assets: `artisan`, application source, route/config files, templates, storage links, migrations if operationally required, and Composer autoload metadata.
- Identify writable paths. Laravel commonly needs write access to `storage` and `bootstrap/cache`.
- Check queue workers, scheduler containers, web entrypoints, health checks, and process supervision requirements.

## Recommended stage separation

A common layout is:

1. **Frontend stage:** use Node.js only to install locked frontend dependencies and build static assets.
2. **Composer stage:** use Composer/PHP tooling to install locked production dependencies.
3. **Runtime stage:** use the selected PHP runtime with only required extensions, libraries, app files, `vendor/`, and built assets.

The final runtime still needs PHP and every extension required by the app. Do not copy the PHP interpreter or extension modules from an incompatible builder image. Prefer compatible official PHP variants and install the runtime shared libraries explicitly.

## Composer guidance

- Use the committed `composer.lock` and `composer install`, not `composer update`, for normal production builds.
- Use `composer install --no-dev --prefer-dist --no-interaction --optimize-autoloader` when development packages are not required at runtime.
- Keep Composer and development dependencies out of the final image unless operational workflows require them.
- Do not disable Composer scripts blindly. Determine whether the project relies on framework/package scripts and execute the required build-time steps safely.
- Check platform compatibility against the final runtime, for example with `composer check-platform-reqs` in an appropriate validation stage/environment.

## Laravel runtime guidance

- Keep required framework files, `vendor/`, and generated frontend assets.
- Do not assume `public/build` can be excluded; confirm the frontend build is executed and copied into the final stage.
- Give the runtime UID/GID ownership of `storage` and `bootstrap/cache` where writes are required.
- Avoid `chmod -R 777`. Use targeted ownership and permissions.
- Keep `.env` and credentials out of the image. Supply environment configuration and secrets at runtime.
- Preserve required entrypoint behavior, PHP-FPM configuration, queue/scheduler process behavior, and graceful shutdown semantics.
- Consider separating web, queue, and scheduler process images/targets when that matches the deployment architecture, while sharing common build stages to avoid duplication.

## Validation checklist

- The final image has the intended PHP version and all required extensions.
- Composer platform requirements pass against the final runtime.
- HTTP requests and health checks work.
- Frontend assets, templates, routes, and migrations needed by deployment are present.
- Laravel writable directories work as a non-root user.
- Queue workers and scheduled jobs start with the correct command.
- The container receives stop signals and shuts down acceptably.
- No Composer cache, Node toolchain, compiler, local `.env`, or private credential is present unless explicitly needed and approved.
