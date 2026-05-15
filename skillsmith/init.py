import os
from jinja2 import Environment, FileSystemLoader
import click

def scaffold_skill(name, framework):
    """Scaffold a new agent skill."""
    env = Environment(
        loader=FileSystemLoader(os.path.join(os.path.dirname(__file__), "templates", framework))
    )
    os.makedirs(name, exist_ok=True)

    # Render templates
    for template_name in env.list_templates():
        template = env.get_template(template_name)
        output_path = os.path.join(name, template_name.replace(".j2", ""))
        os.makedirs(os.path.dirname(output_path), exist_ok=True)
        with open(output_path, "w") as f:
            f.write(template.render(name=name, framework=framework))

    click.echo(f"Skill '{name}' scaffolded successfully!")