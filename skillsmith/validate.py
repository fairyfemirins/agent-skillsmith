import os
import yaml
import click

def validate_skill(path):
    """Validate an agent skill."""
    metadata_path = os.path.join(path, "metadata.yaml")
    if not os.path.exists(metadata_path):
        raise click.ClickException("metadata.yaml not found!")

    with open(metadata_path, "r") as f:
        metadata = yaml.safe_load(f)

    required_fields = ["name", "description", "framework", "author"]
    for field in required_fields:
        if field not in metadata:
            raise click.ClickException(f"Missing required field: {field}")

    click.echo("Skill validation passed!")