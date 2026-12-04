from celery import Celery

from app import create_app
from app.celery import celery


flask_app = create_app()

celery.conf.update(flask_app.config)


class FlaskTask(celery.Task):

    def __call__(self, *args, **kwargs):
        with flask_app.app_context():
            return self.run(*args, **kwargs)


celery.Task = FlaskTask

from app.documents import tasks