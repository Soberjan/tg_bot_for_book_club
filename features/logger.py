import os

log_file = '/home/niger/tg_bot/log.txt'
old_log_file = '/home/niger/tg_bot/old_log.txt'
max_file_size = 100000 # В байтах

def log(msg):
    msg = msg + '\n'

    with open(log_file, 'a+') as log:
        log.seek(0)

        if os.path.getsize(log_file) > max_file_size:
            with open(old_log_file, 'w') as old_log:
                old_log.write(log.read())

            log.seek(0)
            log.truncate()

        log.write(msg)
