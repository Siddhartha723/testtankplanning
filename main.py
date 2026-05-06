import datetime
import getpass
import locale
import logging.config
import os
from pathlib import Path
import sys
import traceback

from PyQt5 import QtCore

from tool import app
from tool.backend import log_config, config
from tool.paths import Paths

logger = logging.getLogger(__name__)

# import threading

try:
    from ctypes import windll  # Only exists on Windows.

    myappid = 'arla.planner.v1'
    windll.shell32.SetCurrentProcessExplicitAppUserModelID(myappid)

except ImportError:
    pass

locale.setlocale(locale.LC_ALL, '')

if QtCore.QT_VERSION >= 0x50501:
    def excepthook(type_, value, traceback_):

        if issubclass(type_, KeyboardInterrupt):
            sys.__excepthook__(type_, value, traceback_)
            return

        logger.error("Uncaught exception", exc_info=(type_, value, traceback_))
        traceback.print_exception(type_, value, traceback_)
        QtCore.qFatal('')


    sys.excepthook = excepthook

if __name__ == "__main__":
    config.current_user = getpass.getuser().lower().replace(' ', '').replace(';', '')  # Sanitize to prevent injection
    log_config_dict = log_config.config_file

    if config.app.DEBUG:
        log_path = Path('logs')

    else:
        log_path = Path(os.getenv('APPDATA')).joinpath('ATPT').joinpath('logs')
        home_path = Path.home().joinpath('ATPT')
        plan_backup = Path(os.getenv('APPDATA')).joinpath('ATPT').joinpath('plan_backups')

        if not home_path.exists():
            home_path.mkdir(parents=True)

        if not plan_backup.exists():
            plan_backup.mkdir(parents=True)

    date_time_str = datetime.datetime.now().strftime('%Y%m%d %H.%M')
    log_config_dict['handlers']['file']['filename'] = str(log_path) + f'\\{date_time_str} log_file.log'
    log_config_dict['handlers']['qtfile']['filename'] = str(log_path) + '\\qt_log_file.log'

    # Important step to make sure this directory exists
    # The user config file will also be saved here
    if not log_path.exists():
        log_path.mkdir(parents=True)

    logging.config.dictConfig(log_config.config_file)

    app.main()
