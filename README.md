# OWLIX

### A Computational Shell for Statistics, Data Science, and Machine Learning

OWLIX is a Python-based computational shell designed to bring essential computational, statistical, and data science operations into a unified command-line environment.

It aims to provide researchers, students, data analysts, statisticians, and engineers with an accessible environment for working with data, performing statistical operations, and exploring computational methods.

Rather than switching constantly between different tools and environments, OWLIX provides a command-driven interface for accessing its supported functionalities.

---

## Features

OWLIX is being developed as a modular computational environment.

Its current project architecture includes:

- **Core and System Commands:** File and directory management, shell utilities, and system-related operations.
- **Application Management:** OWLIX configuration, version information, and application-level commands.
- **Data Management:** Loading, inspecting, cleaning, manipulating, and saving datasets.
- **Statistical Computing:** A dedicated module for statistical operations and computational methods.
- **Machine Learning:** A dedicated module for machine learning functionality.
- **Deep Learning:** A dedicated module for deep learning functionality.
- **Database Operations:** A module for database-related functionality.
- **Data Visualization:** A module for visualization functionality.

The availability of individual commands depends on the current implementation and registered command handlers.

---

## Installation

### Requirements

Before installing OWLIX, ensure that you have:

- Python 3.10 or later
- Git
- pip (Python package installer)

### Install directly from GitHub

Open your terminal or Git Bash and run:

```bash
python -m pip install git+https://github.com/YOUR_USERNAME/OWLIX.git
```

Replace `YOUR_USERNAME` with the GitHub username that owns the repository.

This installs OWLIX and its declared dependencies.

### Verify installation

Check the installed version:

```bash
owlix --version
```

Launch the computational shell:

```bash
owlix
```

---

## Getting Started

After launching OWLIX, you can interact with its command-line environment.

```text
OWLIX>
```

Use the help command to inspect available commands:

```bash
help
```

### Application Management

Display application information:

```bash
owlix --help
```

Display the installed version:

```bash
owlix --version
```

View available OWLIX application modules:

```bash
owlix --list
```

### Data Management

Load a dataset:

```bash
data --load students.csv
```

Inspect its dimensions:

```bash
data --shape
```

Display dataset information:

```bash
data --info
```

Generate descriptive statistics:

```bash
data --describe
```

Calculate the correlation matrix:

```bash
data --correlation
```

Calculate Spearman correlation:

```bash
data --correlation --corr-method spearman
```

Save the active dataset:

```bash
data --save cleaned_data.csv
```

*These examples assume the corresponding commands are available in your installed version.*

---

## Documentation

OWLIX provides HTML documentation to help users understand the commands, their options, syntax, and practical applications.

Open `.docs/index.html` in your web browser to access the documentation portal.

Available manuals:

| Documentation | Description |
|---|---|
| [Commands](.docs/index.html) | Use this to view the main documentation homepage |
| [Core & System Commands](.docs/core_system.html) | Core shell and system commands |
| [OWLIX Application Commands](.docs/owlix.html) | Application management and configuration |
| [Data Commands](.docs/data_commands.html) | Dataset management and data operations |

Documentation will expand as additional OWLIX modules and commands are developed.

---

## Development Installation

If you want to explore the source code or contribute to OWLIX, clone the repository:

```bash
git clone https://github.com/hexa-source/OWLIX.git
```

Navigate into the project directory:

```bash
cd OWLIX
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate it on Git Bash (Windows):

```bash
source .venv/Scripts/activate
```



Install OWLIX in editable mode:

```bash
python -m pip install -e .
```

Launch OWLIX:

```bash
owlix
```

Editable installation allows changes to the source code to be reflected without reinstalling the package.

---

## Updating OWLIX

To upgrade an installation from GitHub:

```bash
python -m pip install --upgrade git+https://github.com/hexa-source/OWLIX.git
```

## Uninstallation

To uninstall OWLIX:

```bash
python -m pip uninstall owlix
```

---


## Contributing

Contributions, suggestions, bug reports, and feature requests are welcome.

If you would like to contribute:

1. Fork the repository.
2. Create a new branch for your changes.
3. Implement and test your changes.
4. Submit a pull request describing your contribution.

Please ensure that new commands follow the existing OWLIX architecture and are properly documented.

---

## Development Status

OWLIX is an actively developing computational shell.

New commands, modules, improvements, and documentation will be introduced progressively.

Some modules listed in the project architecture may still be under development.

---

## License

OWLIX is distributed under the MIT License. See the [LICENSE](LICENSE) file for details.

---

**OWLIX — Bringing Computational Methods into One Environment.**