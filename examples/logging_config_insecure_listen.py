import logging.config

t = logging.config.listen(9999)
t = logging.config.listen(9999, verify=None)
t = logging.config.listen(port=9999, verify=None)


def verify_config(data):
    return None


t = logging.config.listen(9999, verify=verify_config)
