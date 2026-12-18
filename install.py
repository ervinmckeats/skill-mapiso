"""Install a local Mapiso checkout or export a portable archive."""
import argparse
import shutil
import tempfile
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED

SOURCE = Path(__file__).resolve().parent / "skills" / "mapiso"
FILES = ("SKILL.md", "assets/template.html")
TARGETS = {"codex": ".agents", "claude": ".claude", "gemini": ".gemini",
           "copilot": ".copilot"}


def install(root, update=False, dry_run=False):
    target = root.expanduser().absolute() / "mapiso"
    print(target)
    if target.is_symlink() or (target.exists() and not target.is_dir()):
        raise ValueError("Refusing to replace a link or file")
    if target.exists():
        if not update:
            raise ValueError("Already installed. Inspect the folder before using --update.")
        if not (target / "SKILL.md").is_file():
            raise ValueError("Missing SKILL.md, refusing to replace directory")
    if dry_run:
        return
    target.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=target.parent) as temp:
        stage = Path(temp) / "mapiso"
        for name in FILES:
            (stage / name).parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(SOURCE / name, stage / name)
        backup = None
        if target.exists():
            backup = Path(tempfile.mkdtemp(prefix="mapiso-backup-", dir=target.parent)) / "previous.zip"
            with ZipFile(backup, "x", ZIP_DEFLATED) as archive:
                for file in target.rglob("*"):
                    if file.is_symlink():
                        raise ValueError("Remove symlinks before updating")
                    archive.write(file, file.relative_to(target))
            print("Backup:", backup)
            target.rename(Path(temp) / "previous")
        try:
            stage.rename(target)
        except OSError:
            if backup:
                (Path(temp) / "previous").rename(target)
            raise


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    action = parser.add_mutually_exclusive_group(required=True)
    action.add_argument("--agent", choices=TARGETS)
    action.add_argument("--dir", type=Path, help="Parent skills directory")
    action.add_argument("--zip", type=Path, help="Create a new portable ZIP")
    parser.add_argument("--update", action="store_true")
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()
    try:
        if args.zip:
            if args.update:
                parser.error("--update is only for installation")
            print(args.zip)
            if not args.dry_run:
                with ZipFile(args.zip, "x", ZIP_DEFLATED) as archive:
                    for name in FILES:
                        archive.write(SOURCE / name, "mapiso/" + name)
            return
        root = args.dir or Path.home() / TARGETS[args.agent] / "skills"
        install(root, args.update, args.dry_run)
    except (OSError, ValueError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
