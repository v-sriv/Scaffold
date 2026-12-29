import os
import sys

DIRECTORY = os.getcwd()

Boilerplate = {
    "HTML": """<!DOCTYPE html>
<html lang="en">

<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <link rel="stylesheet" href="style.css">
    <script type="module" src="script.js"></script>
    <title>Document</title>
</head>

<body>

</body>

</html>""",
    "CSS": """* {
    box-sizing: border-box;
    margin: 0;
    padding: 0;
}""",
    "JS": 'console.log("Hello World!")',
}


def main():
    if len(sys.argv) <= 1:
        folder_name = "front-end"
    else:
        folder_name = sys.argv[1]

    directory = os.path.join(DIRECTORY, folder_name)
    os.makedirs(directory, exist_ok=True)

    file_path_HTML = os.path.join(directory, "index.html")
    file_path_CSS = os.path.join(directory, "style.css")
    file_path_JS = os.path.join(directory, "script.js")

    with open(file_path_HTML, "w", encoding="utf-8") as f:
        f.write(Boilerplate["HTML"])

    with open(file_path_CSS, "w", encoding="utf-8") as f:
        f.write(Boilerplate["CSS"])

    with open(file_path_JS, "w", encoding="utf-8") as f:
        f.write(Boilerplate["JS"])


if __name__ == "__main__":
    main()
