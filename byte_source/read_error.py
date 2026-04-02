# System imports

# External imports

# User imports

#########################

class ReadError(IOError):
    """ Исключение, возникающее при ошибке чтения байта из источника данных """

    def init(self, message: str, original_exception: Exception = None):
        """
        Args:
            message (str): Описание ошибки.
            original_exception (Exception, optional): Исходное исключение,
                ставшее причиной ошибки. По умолчанию None.
        """
        super().init(message)
        self.original_exception = original_exception