# Installation

## Requirements

- Python 3.8 or higher
- pip package manager

## Installation Methods

### From GitHub

```bash
pip install git+https://github.com/prakashgbid/osa-autonomous.git
```

### From Source

```bash
git clone https://github.com/prakashgbid/osa-autonomous.git
cd osa-autonomous
pip install -e .
```

### Development Installation

```bash
git clone https://github.com/prakashgbid/osa-autonomous.git
cd osa-autonomous
pip install -e ".[dev]"
```

## Verify Installation

```python
import o_s_a_autonomous
print(o_s_a_autonomous.__version__)
```
