# Agent-Skillsmith

**Forge, Validate, and Publish Agent Skills with Ease.**

Agent-Skillsmith is a **CLI tool** for scaffolding, validating, testing, and publishing agent skills for frameworks like `superpowers`, `scientific-agent-skills`, and more.

## Features

| Feature               | Description                                                                 |
|-----------------------|-----------------------------------------------------------------------------|
| `skillsmith init`     | Scaffold a new agent skill with boilerplate code.                          |
| `skillsmith validate` | Validate skill metadata, dependencies, and functionality.                  |
| `skillsmith publish`  | Publish skills to GitHub, Hugging Face, or a custom registry.              |
| `skillsmith test`     | Run unit tests and integration tests for the skill.                        |
| `skillsmith docs`     | Auto-generate documentation from skill metadata.                           |

## Installation

```bash
pip install agent-skillsmith
```

## Usage

### 1. Scaffold a New Skill

```bash
skillsmith init my_skill --framework python
```

### 2. Validate a Skill

```bash
skillsmith validate my_skill
```

### 3. Publish a Skill

```bash
skillsmith publish my_skill --registry github
```

### 4. Run Tests

```bash
skillsmith test my_skill
```

### 5. Generate Documentation

```bash
skillsmith docs my_skill
```

## Example

```bash
# Scaffold a new skill
skillsmith init hello_world --framework python

# Validate the skill
skillsmith validate hello_world

# Run tests
skillsmith test hello_world

# Publish to GitHub
skillsmith publish hello_world --registry github
```

## License

MIT