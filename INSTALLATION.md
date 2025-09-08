# Installation Guide

This guide provides detailed installation instructions for the ListenBrainz Music Data Analysis project across different operating systems.

## Prerequisites

- **Python 3.8+** (recommended: Python 3.9 or higher)
- **pip** package manager
- **Homebrew** (for macOS users)

## Installation by Operating System

### macOS Installation

#### 1. Install Python 3.8+

Check if Python is already installed:
```bash
python3 --version
```

If Python is not installed or you need a newer version:

**Option A: Using Homebrew (Recommended)**
```bash
# Install Homebrew if you don't have it
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"

# Install Python
brew install python
```

**Option B: Download from python.org**
Visit [https://www.python.org/downloads/macos/](https://www.python.org/downloads/macos/) and download the latest version.

#### 2. Set up the Project

**Clone/Download the project:**
```bash
# Clone the repository (if using git)
git clone [repository-url]
cd music-data-analysis

# Or if downloaded as ZIP, extract and navigate
cd path/to/music-data-analysis
```

**Create and activate virtual environment:**
```bash
# Create virtual environment
python3 -m venv .venv

# Activate virtual environment
source .venv/bin/activate

# Verify activation (should show (.venv) in terminal prompt)
which python
```

**Install dependencies:**
```bash
# Upgrade pip to latest version
pip install --upgrade pip

# Install project dependencies
pip install -r requirements.txt

# Verify installation
pip list
```

#### 3. Dataset Setup

```bash
# Create data directory if it doesn't exist
mkdir -p data

# Place your dataset.txt file in the data directory
# The file should be named exactly: data/dataset.txt
ls -la data/dataset.txt  # Verify file exists
```

### Windows Installation

#### 1. Install Python

1. Download Python from [python.org](https://www.python.org/downloads/)
2. During installation, make sure to check "Add Python to PATH"
3. Verify installation by opening Command Prompt or PowerShell:
   ```cmd
   python --version
   ```

#### 2. Set up the Project

Open Command Prompt or PowerShell and navigate to project directory:

```cmd
# Navigate to project directory
cd path\to\music-data-analysis

# Create virtual environment
python -m venv venv

# Activate virtual environment
venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

#### 3. Dataset Setup

```cmd
# Create data directory
mkdir data

# Place dataset.txt in the data directory
# Verify file exists
dir data\dataset.txt
```

### Linux (Ubuntu/Debian) Installation

#### 1. Install Python and Dependencies

```bash
# Update package list
sudo apt update

# Install Python, pip, and venv
sudo apt install python3 python3-pip python3-venv
```

#### 2. Set up the Project

Follow the same steps as macOS:

```bash
# Navigate to project directory
cd path/to/music-data-analysis

# Create virtual environment
python3 -m venv .venv

# Activate virtual environment
source .venv/bin/activate

# Install dependencies
pip install --upgrade pip
pip install -r requirements.txt
```

#### 3. Dataset Setup

```bash
# Create data directory
mkdir -p data

# Place dataset.txt in the data directory
ls -la data/dataset.txt  # Verify file exists
```

## Verification

After installation, verify everything is working:

```bash
# Ensure virtual environment is activated
# You should see (.venv) in your terminal prompt

# Verify Python version
python --version

# Verify required packages are installed
pip list

# Test dataset validation
python scripts/validate_dataset.py

# Run a quick ETL test (optional)
python scripts/run_script.py
```

## Troubleshooting

### macOS Specific Issues

#### Homebrew Not Installed
```bash
# Install Homebrew
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"

# For Apple Silicon Macs, add Homebrew to PATH
echo 'eval "$(/opt/homebrew/bin/brew shellenv)"' >> ~/.zshrc
source ~/.zshrc
```

#### Python Command Not Found
```bash
# Check if Python is installed
python3 --version

# Install Python via Homebrew
brew install python

# Create aliases (add to ~/.zshrc)
echo 'alias python=python3' >> ~/.zshrc
echo 'alias pip=pip3' >> ~/.zshrc
source ~/.zshrc
```

#### Virtual Environment Issues
```bash
# Check if virtual environment is active
echo $VIRTUAL_ENV

# Deactivate current environment
deactivate

# Remove and recreate virtual environment
rm -rf .venv
python3 -m venv .venv
source .venv/bin/activate

# Reinstall dependencies
pip install --upgrade pip
pip install -r requirements.txt
```

#### Permission Issues
```bash
# Fix file permissions
chmod +x scripts/*.py
chmod 644 data/dataset.txt

# Check directory permissions
ls -la data/
```

#### M1/M2 Mac Specific Issues
```bash
# Verify you're using ARM64 Python
python3 -c "import platform; print(platform.machine())"

# Should show 'arm64' for M1/M2 Macs
# If showing 'x86_64', reinstall Python via Homebrew
```

### Windows Specific Issues

#### Python Not in PATH
1. Reinstall Python from python.org
2. During installation, check "Add Python to PATH"
3. Restart Command Prompt/PowerShell

#### Virtual Environment Activation Issues
```cmd
# Try different activation methods
venv\Scripts\activate.bat
# or
venv\Scripts\Activate.ps1

# If PowerShell execution policy issues:
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

### Linux Specific Issues

#### Missing Development Headers
```bash
# Install development packages
sudo apt install python3-dev build-essential

# For other distributions, use appropriate package manager:
# CentOS/RHEL: sudo yum install python3-devel gcc
# Fedora: sudo dnf install python3-devel gcc
```

### General Issues

#### Dataset Not Found
```bash
# Verify file location and name
ls -la data/dataset.txt

# Check file size
wc -l data/dataset.txt

# Verify file format (first few lines)
head -3 data/dataset.txt
```

#### Memory Issues with Large Datasets
```bash
# Monitor memory usage
top -p $(pgrep python)

# Check available memory
free -h  # Linux
vm_stat  # macOS

# Reduce batch size in ETL if needed
# Edit scripts/run_script.py: load_data_to_database(batch_size=5000)
```

#### Import Errors
```bash
# Verify all dependencies are installed
pip list

# Reinstall dependencies if needed
pip install --upgrade --force-reinstall -r requirements.txt

# Check virtual environment is activated
which python  # Should point to .venv/bin/python
```

## Environment Management

### Activating/Deactivating Virtual Environment

**macOS/Linux:**
```bash
# Activate
source .venv/bin/activate

# Deactivate
deactivate
```

**Windows:**
```cmd
# Activate
venv\Scripts\activate

# Deactivate
deactivate
```

### Managing Dependencies

```bash
# Install new package
pip install package-name

# Update requirements.txt
pip freeze > requirements.txt

# Install from requirements.txt
pip install -r requirements.txt

# Update all packages
pip list --outdated
pip install --upgrade package-name
```

## Next Steps

After successful installation:

1. **Place your dataset** in `data/dataset.txt`
2. **Run the ETL pipeline**: `python scripts/run_script.py`
3. **Execute analysis**: `python scripts/analysis.py`
4. **Review results** in the terminal output

For usage instructions, see the main [README.md](README.md) file.