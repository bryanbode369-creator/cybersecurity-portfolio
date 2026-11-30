"""
Automate updating an IP allow list.

Scenario: Only approved IP addresses may access a restricted file. When
employees leave or devices are retired, their IPs must be removed from the
allow list. Doing this by hand is slow and error-prone, so this script
automates it.
"""


def update_allow_list(allow_list, remove_list):
    """Return the allow list with every address in remove_list removed.

    Args:
        allow_list: list of IP address strings currently allowed.
        remove_list: list of IP address strings to remove.
    """
    remove_set = set(remove_list)
    return [ip for ip in allow_list if ip not in remove_set]


def update_file(import_file, remove_list):
    """Read an allow list from a file, remove addresses, write it back."""
    with open(import_file, "r") as f:
        allow_list = f.read().split()

    allow_list = update_allow_list(allow_list, remove_list)

    with open(import_file, "w") as f:
        f.write("\n".join(allow_list))


if __name__ == "__main__":
    allowed = ["192.168.25.60", "192.168.140.81", "192.168.203.198", "192.168.218.219"]
    to_remove = ["192.168.203.198", "192.168.218.219"]
    print("Before:", allowed)
    print("After: ", update_allow_list(allowed, to_remove))
