cd "$(dirname "$0")"; npx esbuild src/app.js --bundle --minify --format=esm --target=safari15 --outfile=pub/app.js --log-level=warning
