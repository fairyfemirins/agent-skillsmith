import click
from skillsmith import init, validate, publish, test, docs


@click.group()
def cli():
    """Forge, Validate, and Publish Agent Skills with Ease."""
    pass


@cli.command()
@click.argument("name")
@click.option("--framework", default="python", help="Agent framework to scaffold for.")
def init(name, framework):
    """Scaffold a new agent skill."""
    from skillsmith.init import scaffold_skill
    scaffold_skill(name, framework)


@cli.command()
@click.argument("path", default=".")
def validate(path):
    """Validate an agent skill."""
    from skillsmith.validate import validate_skill
    validate_skill(path)


@cli.command()
@click.argument("path", default=".")
@click.option("--registry", default="github", help="Registry to publish to (github/huggingface/custom).")
def publish(path, registry):
    """Publish an agent skill."""
    from skillsmith.publish import publish_skill
    publish_skill(path, registry)


@cli.command()
@click.argument("path", default=".")
def test(path):
    """Run tests for an agent skill."""
    from skillsmith.test import run_tests
    run_tests(path)


@cli.command()
@click.argument("path", default=".")
def docs(path):
    """Generate documentation for an agent skill."""
    from skillsmith.docs import generate_docs
    generate_docs(path)


if __name__ == "__main__":
    cli()