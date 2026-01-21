# Caesar Cipher Tool

A command-line Python tool for encrypting, decrypting, and cracking Caesar cipher messages.

## Overview

This Caesar Cipher Tool allows you to:
- **Encrypt** text using a specified shift key
- **Decrypt** text when you know the shift key
- **Crack** encrypted messages using brute force attack (tries all 26 possible shifts)

## Installation
1.  **Clone the repository:**
    ```bash
    git clone https://github.com/ghassen28-hbt/Caesar-Cipher-Tool.git

2.  **Navigate into the directory:**
    ```bash
    cd caesar-cipher-tool
    ```

3.  **Run the tool:**
    ```bash
    python caesar_tool.py --help
    ```
### Prerequisites
- Python 3.6 or higher


### Basic Commands
-s/--shift: Set custom shift key
-d/--decrypt: Decrypt mode
-cf/--crack: Brute force/crack mode

#### Encrypt text (default shift of 13)
```bash
python caesar_tool.py "Hello World"
```

#### Encrypt with custom shift key
```bash
python caesar_tool.py "Hello World" -s 5
python caesar_tool.py "Hello World" --shift 5
```

#### Decrypt text with known shift key
```bash
python caesar_tool.py "Mjqqt Bnsitbx" -d 5
python caesar_tool.py "Mjqqt Bnsitbx" --decrypt 5
```

#### Crack/brute force (try all shifts)
```bash
python caesar_tool.py "Mjqqt Bnsitbx" -cf
python caesar_tool.py "Mjqqt Bnsitbx" --crack
```

### Arguments

| Argument | Short | Type | Description |
|----------|-------|------|-------------|
| text | — | string | The text to process (required) |
| --shift | -s | integer | The shift key for encryption/decryption (default: random 1-25) |
| --decrypt | -d | flag | Decrypt the text instead of encrypting |
| --crack | -cf | flag | Brute force attack - try all 26 possible shifts |

## Examples

### Example 1: Encrypt a message
```bash
python caesar_tool.py "HELLO" -s 3
```
Output: `KHOOR`

### Example 2: Decrypt a message
```bash
python caesar_tool.py "KHOOR" -d 3
```
Output: `HELLO`

### Example 3: Crack an encrypted message (unknown shift)
```bash
python caesar_tool.py "KHOOR" -cf
```
Output:
```
[BRUTE FORCE ATTACK] Attempting all 26 shifts for: 'KHOOR'

Shift -01: JGNNQ
Shift -02: IFMMP
Shift -03: HELLO
...
```

