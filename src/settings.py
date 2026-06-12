from pydantic import BaseModel, field_validator


class Settings(BaseModel):
    """
    Configuration model for OpenAI client settings.

    Attributes
    ----------
    api_key : str
        API key used to authenticate requests to OpenAI services.
    model : str, default="gpt-4.1-mini"
        Name of the OpenAI model to use.
    """

    api_key: str
    model: str = "gpt-4.1-mini"

    @field_validator("api_key")
    def validate_api_key(cls, value):
        """
        Validate and normalize the API key.

        Parameters
        ----------
        value : str
            API key provided by the user.

        Returns
        -------
        str
            Trimmed API key string.

        Raises
        ------
        ValueError
            If the API key is empty after removing whitespace.
        """
        value = value.strip()

        if not value:
            raise ValueError("No OpenAI API key provided")

        return value

    @field_validator("model")
    def validate_model(cls, value):
        """
        Validate and normalize the model name.

        Parameters
        ----------
        value : str
            Model name provided by the user.

        Returns
        -------
        str
            Trimmed model name.

        Raises
        ------
        ValueError
            If the model name is empty after removing whitespace.
        """
        value = value.strip()

        if not value:
            raise ValueError("Model cannot be empty")

        return value
