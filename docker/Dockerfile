#base image
FROM python:3.9

#working directory
WORKDIR /test

#copy
COPY . /test

#run
RUN pip install -r requirements.txt

#port
EXPOSE 5000

#command
CMD [ "python", "./test.py" ]