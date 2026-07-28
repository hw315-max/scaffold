# scaffold

`scaffold.py` creates a new project directory, writes starter files, initializes
Git, and makes the initial commit. It uses only the Python standard library.

## Requirements

- Python 3.9 or later
- Git installed and available on `PATH`
- Optional: the GitHub CLI (`gh`) installed and authenticated when using
  `--github`

## Usage

Run the script from this directory:

```powershell
python scaffold.py PROJECT_NAME [options]
```

For example, create a Python project in the current directory:

```powershell
python scaffold.py my-app
```

Create a Node project under a chosen parent directory with a custom description:

```powershell
python scaffold.py my-app --dir C:\Projects --platform node --desc "A useful app."
```

Create a public GitHub repository after the local Git repository is initialized:

```powershell
python scaffold.py my-app --github
```

## Options

| Option | Description |
| --- | --- |
| `name` | Required project name. The project is created in `<dir>/<name>/`. |
| `-d`, `--dir DIR` | Parent directory; defaults to the current directory. |
| `-p`, `--platform PLATFORM` | One of `python`, `node`, or `generic`; defaults to `python`. |
| `-g`, `--github` | Runs `gh repo create --public --source . --push` after the initial commit. |
| `--desc TEXT` | README description; defaults to `A project named <name>.` |

## Generated files

Every project receives `README.md` and `.gitignore`. The README includes its
name, description, Quick Start, and MIT license sections. Python projects also
receive `requirements.txt`; Node projects receive `package.json` with a `name`
field. The `.gitignore` is copied from the repository's hidden
`.gitignore_template`.

After file creation, the tool runs `git init`, `git add -A`, and
`git commit -m "Initial commit"`. With `--github`, it then creates and pushes a
public GitHub repository.
