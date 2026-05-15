import os
import yaml
import click

def generate_docs(path):
    """Generate documentation for an agent skill."""
    metadata_path = os.path.join(path, "metadata.yaml")
    if not os.path.exists(metadata_path):
        raise click.ClickException("metadata.yaml not found!")

    with open(metadata_path, "r") as f:
        metadata = yaml.safe_load(f)

    readme_path = os.path.join(path, "README.md")
    with open(readme_path, "w") as f:
        f.write(f"# {metadata['name']}\n\n")
        f.write(f"**Description:** {metadata['description']}\n\n")
        f.write(f"**Framework:** {metadata['framework']}\n\n")
        f.write(f"**Author:** {metadata['author']}\n")

    click.echo("Documentation generated!")