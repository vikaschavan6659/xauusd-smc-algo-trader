from dataclasses import dataclass


@dataclass
class ExecutionError:

    message: str

    exception: Exception | None = None

    def __str__(self):

        if self.exception:
            return f"{self.message} : {self.exception}"

        return self.message