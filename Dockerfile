FROM python:3.10-slim

WORKDIR /pushnia

COPY task1.py .
COPY 14_pushnia.py .

ENV STUDENT_SURNAME="Pushnia"

CMD ["/bin/bash"]