
# Handwritten Text Generator using Python

## Description

This project converts user-entered text into a handwritten-style image using Python's Pillow (PIL) library.

It uses the Caveat handwriting font to generate handwritten text and saves the converted output as a PNG image.

## Technologies Used

- Python
- Pillow (PIL)
- Textwrap
- Caveat Handwriting Font

## Features

- Accepts text from the user.
- Converts normal text into handwritten-style text.
- Supports custom text color using RGB values.
- Automatically wraps long text into multiple lines.
- Saves the generated handwriting as a PNG image.
- Works locally without requiring an external API.

## Project Structure

```text
9. Handwritten Assignments/
│
├── static/
│
├── Caveat-VariableFont_wght.ttf
├── Caveat.zip
├── demo.png
├── main.py
├── OFL.txt
└── README.md
```

## Installation

Install the required library:

```bash
python -m pip install pillow
```

## How to Run

1. Clone or download this repository.
2. Open the project folder in VS Code.
3. Make sure the Caveat font file is available in the project directory.
4. Run the following command:

```bash
python main.py
```

5. Enter the text you want to convert.
6. The generated handwritten image will be saved as `demo.png`.

## Sample Input

```text
hi, My self hp victus
```

## Output

The program generates a handwritten-style image named:

```text
demo.png
```

## Font Information

This project uses the **Caveat Variable Font** from Google Fonts.

The font is distributed under the SIL Open Font License (OFL).

## Developer

**Mikhilesh Patha**

GitHub: https://github.com/PathaMikhilesh

---

*Developed using Python and Pillow.*
