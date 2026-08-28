# DevToolbox 🛠️

A modular, lightweight Python utility designed to automate routine developer workflows, including directory management, file hashing, and data serialization.

## Features
- **Smart Directory Organizer:** Automatically categories files based on extension.
- **Cryptographic File Hasher:** Computes SHA-256 and MD5 checksums for integrity verification.
- **JSON Validator & Prettifier:** Parses and standardizes unstructured payload formats.

## Installation
git clone https://github.com/traisrais11/my_first_project.git
cd my_first_project

## Quick Start
from dev_toolbox import DevToolbox

# Format JSON
formatted = DevToolbox.json_formatter('{"dev": true}')
print(formatted)

## Running Tests
python -m unittest test_toolbox.py

## License
MIT License - Open for community contributions.
