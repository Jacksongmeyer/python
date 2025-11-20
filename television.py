class Television:
    """
    A Television model that supports power, mute, channel control,
    and volume adjustment within fixed limits.
    """

    MIN_VOLUME: int = 0
    MAX_VOLUME: int = 2
    MIN_CHANNEL: int = 0
    MAX_CHANNEL: int = 3

    def __init__(self) -> None:
        """
        Initialize the television with default power, mute,
        volume, and channel states.
        """
        self.__status: bool = False
        self.__muted: bool = False
        self.__volume: int = Television.MIN_VOLUME
        self.__channel: int = Television.MIN_CHANNEL

    def power(self) -> None:
        """
        Toggle the power state of the television.
        """
        self.__status = not self.__status

    def mute(self) -> None:
        """
        Toggle mute state when the television is powered on.
        """
        if self.__status:
            self.__muted = not self.__muted

    def channel_up(self) -> None:
        """
        Increase the channel by one when powered on, wrapping at max.
        """
        if not self.__status:
            return
        if self.__channel >= Television.MAX_CHANNEL:
            self.__channel = Television.MIN_CHANNEL
        else:
            self.__channel += 1

    def channel_down(self) -> None:
        """
        Decrease the channel by one when powered on, wrapping at min.
        """
        if not self.__status:
            return
        if self.__channel <= Television.MIN_CHANNEL:
            self.__channel = Television.MAX_CHANNEL
        else:
            self.__channel -= 1

    def volume_up(self) -> None:
        """
        Increase the volume when powered on. If muted, unmute first.
        """
        if not self.__status:
            return
        if self.__muted:
            self.__muted = False
        if self.__volume < Television.MAX_VOLUME:
            self.__volume += 1

    def volume_down(self) -> None:
        """
        Decrease the volume when powered on. If muted, unmute first.
        """
        if not self.__status:
            return
        if self.__muted:
            self.__muted = False
        if self.__volume > Television.MIN_VOLUME:
            self.__volume -= 1

    def __str__(self) -> str:
        """
        Return the formatted string representing power, channel, and volume.
        """
        printed_volume: int = 0 if self.__muted else self.__volume
        return f"Power = {self.__status}, Channel = {self.__channel}, Volume = {printed_volume}"
