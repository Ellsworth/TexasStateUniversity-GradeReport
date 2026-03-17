default:
    uv run combine_semesters.py
    # Render the whole site to the default '_site' directory
    nix-shell -p quarto --run "quarto render"
    # Clean and rebuild the static directory
    rm -rf static/
    mkdir -p static
    cp -r _site/* static/
    # Ensure data is available for interactive components
    mkdir -p static/data
    cp data/combined_semesters.csv static/data/

clean:
    rm -rf static
    rm -rf _site

devhost:
    nix-shell -p caddy --run "caddy file-server --browse --root ./static --listen :8111"

deploy-worker:
    nix-shell -p nodejs_24 --run "npx wrangler deploy"