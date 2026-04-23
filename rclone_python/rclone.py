import json
from pathlib import Path
import re
from functools import wraps
from shutil import which
import tempfile
from typing import Optional, Tuple, Union, List, Dict, Callable

from rclone_python import utils
from rclone_python.hash_types import HashTypes
from rclone_python.remote_types import RemoteTypes
from rclone_python.logs import logger


def __check_installed(func):
    @wraps(func)
    pass


def set_config_file(config_file: str):
    """Change the config file used by this wrapper."""
    pass


def set_executable_file(executable_file: str, validate: bool = True):
    """Change the rclone executable path used by this wrapper.

    Args:
        executable_file (str): The path to the rclone executable.
        validate (bool): If True, validates that the path exists. Defaults to True.

    Raises:
        FileNotFoundError: If validate is True and the executable path does not exist.
    """
    pass


def set_log_level(level: int):
    """Change the log level of this wrapper.

    Args:
        level (int): The log level to use.
    """
    pass


def is_installed() -> bool:
    """
    :return: True if rclone is correctly installed on the system or a valid custom executable path is set.
    """
    pass


@__check_installed
def about(path: str) -> Dict:
    """
    Executes the rclone about command and returns the retrieved json as a dictionary.
    All sizes are in number of bytes. This command can be run with local and remote paths.
    :param remote_name: The name of the remote to examine.
    :return: Dictionary with remote properties.
    """
    pass


@__check_installed
def check_remote_existing(remote_name: str) -> bool:
    """
    Returns True, if the specified rclone remote is already configured.
    :param remote_name: The name of the remote to check.
    :return: True if the remote exists, False otherwise.
    """
    pass


@__check_installed
def create_remote(
    remote_name: str,
    remote_type: Union[str, RemoteTypes],
    client_id: Union[str, None] = None,
    client_secret: Union[str, None] = None,
    **kwargs,
):
    """Creates a new remote with name, type and options.

    Args:
        remote_name (str): Name of the new remote.
        remote_type (Union[str, RemoteTypes]): The type of the remote (e.g. "onedrive", RemoteTypes.dropbox, ...)
        client_id (str, optional): OAuth Client Id.
        client_secret (str, optional): OAuth Client Secret.
        **kwargs: Additional key value pairs that can be used with the "rclone config create" command.
    """
    pass


@__check_installed
def mkdir(
    path: str,
    args=None,
):
    """
    Make the path if it doesn't already exist.
    :param path: The path to the file to run the mkdir command on.
    :param args: List of additional arguments/ flags.
    """
    pass


@__check_installed
def cat(
    path: str,
    count: Optional[int] = None,
    head: Optional[int] = None,
    offset: Optional[int] = None,
    tail: Optional[int] = None,
    args=None,
) -> str:
    """
    Outputs a single file.
    :param path: The path to the file to run the cat command on.
    :param count: Only print N characters.
    :param head: Only print the first N characters.
    :param offset: Start printing at offset N (or from end when offset is negative)
    :param tail: Only print the last N characters.
    :param args: List of additional arguments/ flags.
    """
    pass


def copy(
    in_path: str,
    out_path: str,
    ignore_existing=False,
    show_progress=True,
    listener: Callable[[Dict], None] = None,
    args=None,
    pbar=None,
):
    """
    Copies a file or a directory from a src path to a destination path.
    :param in_path: The source path to use. Specify the remote with 'remote_name:path_on_remote'
    :param out_path: The destination path to use. Specify the remote with 'remote_name:path_on_remote'
    :param ignore_existing: If True, all existing files are ignored and not overwritten.
    :param show_progress: If true, show a progressbar.
    :param listener: An event-listener that is called with every update of rclone.
    :param args: List of additional arguments/ flags.
    :param pbar: Optional progress bar for integration with custom TUI
    """
    pass


def copyto(
    in_path: str,
    out_path: str,
    ignore_existing=False,
    show_progress=True,
    listener: Callable[[Dict], None] = None,
    args=None,
    pbar=None,
):
    """
    Copies a file or a directory from a src path to a destination path and is typically used when renaming a file is necessary.
    :param in_path: The source path to use. Specify the remote with 'remote_name:path_on_remote'
    :param out_path: The destination path to use. Specify the remote with 'remote_name:path_on_remote'
    :param ignore_existing: If True, all existing files are ignored and not overwritten.
    :param show_progress: If true, show a progressbar.
    :param listener: An event-listener that is called with every update of rclone.
    :param args: List of additional arguments/ flags.
    :param pbar: Optional progress bar for integration with custom TUI
    """
    pass


def move(
    in_path: str,
    out_path: str,
    ignore_existing=False,
    show_progress=True,
    listener: Callable[[Dict], None] = None,
    args=None,
    pbar=None,
):
    """
    Moves a file or a directory from a src path to a destination path.
    :param in_path: The source path to use. Specify the remote with 'remote_name:path_on_remote'
    :param out_path: The destination path to use. Specify the remote with 'remote_name:path_on_remote'
    :param ignore_existing: If True, all existing files are ignored and not overwritten.
    :param show_progress: If true, show a progressbar.
    :param listener: An event-listener that is called with every update of rclone.
    :param args: List of additional arguments/ flags.
    :param pbar: Optional progress bar for integration with custom TUI
    """
    pass


def moveto(
    in_path: str,
    out_path: str,
    ignore_existing=False,
    show_progress=True,
    listener: Callable[[Dict], None] = None,
    args=None,
    pbar=None,
):
    """
    Moves a file or a directory from a src path to a destination path and is typically used when renaming is necessary.
    :param in_path: The source path to use. Specify the remote with 'remote_name:path_on_remote'
    :param out_path: The destination path to use. Specify the remote with 'remote_name:path_on_remote'
    :param ignore_existing: If True, all existing files are ignored and not overwritten.
    :param show_progress: If true, show a progressbar.
    :param listener: An event-listener that is called with every update of rclone.
    :param args: List of additional arguments/ flags.
    :param pbar: Optional progress bar for integration with custom TUI
    """
    pass


def sync(
    src_path: str,
    dest_path: str,
    show_progress=True,
    listener: Callable[[Dict], None] = None,
    args=None,
    pbar=None,
):
    """
    Sync the source to the destination, changing the destination only. Doesn't transfer files that are identical on source and destination, testing by size and modification time or MD5SUM.
    :param in_path: The source path to use. Specify the remote with 'remote_name:path_on_remote'
    :param out_path: The destination path to use. Specify the remote with 'remote_name:path_on_remote'
    :param show_progress: If true, show a progressbar.
    :param listener: An event-listener that is called with every update of rclone.
    :param args: List of additional arguments/ flags.
    :param pbar: Optional progress bar for integration with custom TUI
    """
    pass


@__check_installed
def get_remotes() -> List[str]:
    """
    :return: A list of all available remotes.
    """
    pass


@__check_installed
def purge(path: str, args=None):
    """
    Purges the specified folder. This means that unlike with delete, also all the folders are removed.
    :param args: List of additional arguments/ flags.
    :param path: The path of the folder that should be purged.
    """
    pass


@__check_installed
def delete(path: str, args=None):
    """
    Deletes a file or a folder. When deleting a folder, all the files in it and it's subdirectories are removed,
    but not the folder structure itself.
    :param args: List of additional arguments/ flags.
    :param path: The path of the folder that should be deleted.
    """
    pass


@__check_installed
def link(
    path: str,
    expire: Union[str, None] = None,
    unlink=False,
    args=None,
) -> str:
    """
    Generates a public link to a file/directory.
    :param path: The path to the file/directory that a public link should be created, retrieved or removed for.
    :param expire: The amount of time that the link will be valid (not supported by all backends).
    :param unlink: If true, remove existing public links to the file or directory (not supported by all backends).
    :param args: List of additional arguments/ flags.
    :return: The link to the given file or directory.
    """
    pass


@__check_installed
def ls(
    path: str,
    max_depth: Union[int, None] = None,
    dirs_only=False,
    files_only=False,
    args=None,
) -> List[Dict[str, Union[int, str]]]:
    """
    Lists the files in a directory.
    :param path: The path to the folder that should be examined.
    :param max_depth: The maximum depth for file search. If max_depth=1 only the files in the selected folder but not
    in its subdirectories will be included.
    :param files_only: If true only files will be returned.
    :param dirs_only: If true, only dirs will be returned.
    :param args: List of additional arguments/ flags.
    :return: List of dicts containing file properties.
    """
    pass


@__check_installed
def size(
    path: str,
    args: List[str] = None,
) -> Dict:
    """Returns the total size and number of objects in the path.

    Args:
        path (str): The path to calculate the total size on.
        args (List[str], optional): Optional additional list of flags.

    Returns:
        Dict: Dictionary containing the file count, total file size in bytes and number of empty items.
    """
    pass


@__check_installed
def tree(
    path: str,
    args: List[str] = None,
) -> str:
    """Returns the contents of the remote path in a tree like fashion.

    Args:
        path (str): The path from which the tree should be generated
        args (List[str], optional): Optional additional list of flags.

    Returns:
        str: String containing the file tree.
    """
    pass


@__check_installed
def hash(
    hash: Union[str, HashTypes],
    path: str,
    download=False,
    checkfile: Optional[str] = None,
    output_file: Optional[str] = None,
    args: List[str] = None,
) -> Union[None, str, bool, Dict[str, str], Dict[str, bool]]:
    """Produces a hashsum file for all the objects in the path.

    Args:
        hash (Union[str, HashTypes]): The hash algorithm to use, e.g. sha1. Depends on the backend used.
        path (str): The path to the file/ folder to generate hashes for.
        download (bool, optional): Download the file and hash it locally. Useful when the backend does not support the selected hash algorithm.
        checkfile (Optional[str], optional):  Validate hashes against a given SUM file instead of printing them.
        output_file (Optional[str], optional): Output hashsums to a file rather than the terminal (same format as the checkfile).
        args (List[str], optional): Optional additional list of flags.

    Raises:
        RcloneException: Raised when the rclone command does not succeed.

    Returns:
        Union[None, str, bool, Dict[str, str], Dict[str, bool]]: 3 different modes apply based on the inputs:
            1)  Nothing is returned when output file is set.
            2)  When checkfile is set, a dictionary is returned with file names as keys.
                The values are either True or False, depending on wether the file is valid ot not.
                In the special case of only a single file, True or False is directly returned.
            3)  If neither checkfile nor output_file is set, a dictionary is returned with file names as keys.
                The values are the individual hash sums.
                In the special case of only a single file, the hashsum is directly returned.
    """
    pass


@__check_installed
def check(
    source: str,
    dest: str,
    combined: str = None,
    size_only: bool = False,
    download: bool = False,
    one_way: bool = False,
    args: List[str] = None,
) -> Tuple[bool, List[Tuple[str, str]]]:
    """Checks the files in the source and destination match.

    Args:
        source (str): The source path.
        dest (str): The destination path.
        combined (str, optional): Path to the combined file. Defaults to None.
        size_only (bool, optional): Only compare the sizes not the hashes as well. Use this for a quick check. Defaults to False.
        download (bool, optional): Download the data from both remotes and check them against each other on the fly. This can be useful for remotes that don't support hashes or if you really want to check all the data. Defaults to False.
        one_way (bool, optional): Only check that files in the source match the files in the destination, not the other way around. This means that extra files in the destination that are not in the source will not be detected. Defaults to False.
        args (List[str], optional): Optional additional list of flags and arguments. Defaults to None.

    Raises:
        utils.RcloneException: Raised when the rclone command does not succeed.

    Returns:
        Tuple[bool, List[Tuple[str, str]]]: The bool is true if source and dest match.
                                            The list contains a symbol and all file paths in both directories. The following symbols are used:
                                                "=" path means path was found in source and destination and was identical
                                                "-" path means path was missing on the source, so only in the destination
                                                "+" path means path was missing on the destination, so only in the source
                                                "*" path means path was present in source and destination but different.
                                                "!" path means there was an error reading or hashing the source or dest.

    """
    pass


@__check_installed
def version(
    check=False,
    args: List[str] = None,
) -> Union[str, Tuple[str]]:
    """Get the rclone version number.

    Args:
        check (bool, optional): Whether to do an online check to compare your version with the latest release and the latest beta. Defaults to False.
        args (List[str], optional): Optional additional list of flags. Defaults to None.

    Returns:
        Union[str, Set[str, str, str]]: When check is False, returns string of current version. When check is True returns installed version, lastest version and latest beta version.
    """
    pass


@__check_installed
def _rclone_transfer_operation(
    in_path: str,
    out_path: str,
    command: str,
    command_descr: str,
    ignore_existing=False,
    show_progress=True,
    listener: Callable[[Dict], None] = None,
    args=None,
    pbar=None,
):
    """Executes the rclone transfer operation (e.g. copyto, move, ...) and displays the progress of every individual file.

    Args:
        in_path (str): The source path to use. Specify the remote with 'remote_name:path_on_remote'
        out_path (str): The destination path to use. Specify the remote with 'remote_name:path_on_remote'
        command (str): The rclone command to execute (e.g. rclone copyto)
        command_descr (str): The description to this command that should be displayed.
        ignore_existing (bool, optional): If True, all existing files are ignored and not overwritten.
        show_progress (bool, optional): If true, show a progressbar.
        listener (Callable[[Dict], None], optional): An event-listener that is called with every update of rclone.
        args: List of additional arguments/ flags.
        pbar: a rich.Progress created under a parent live session
    """
    pass
