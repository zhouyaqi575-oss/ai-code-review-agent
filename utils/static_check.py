import subprocess


def run_pylint(file_name):
    result = subprocess.run(
        ["pylint", file_name],
        capture_output=True,
        text=True
    )

    return result.stdout
