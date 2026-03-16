default:
    uv run combine_semesters.py
    nix-shell -p quarto --run "quarto render index.qmd"
    rm -rf static/
    mkdir -p static/data
    mv index.html static/
    mv index_files static/
    cp data/combined_semesters.csv static/data/

clean:
    rm -rf static

devhost:
    caddy file-server --browse --root ./static --listen :8111

deploy-worker:
    npx wrangler deploy