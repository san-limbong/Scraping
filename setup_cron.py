from crontab import CronTab

cron = CronTab(user=True)
job = cron.new(
    command='/usr/bin/python3 /home/san-limbong/dicoding_cron/main.py >> /home/san-limbong/dicoding_cron/cron.log 2>&1',
    comment='Scraping productstoscrape'
)
job.minute.every(3)

cron.write()
print('Scraping data sudah dijadwalkan.')
