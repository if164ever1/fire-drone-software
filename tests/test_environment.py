def test_core_imports():
    import pymavlink
    import fastapi
    import uvicorn
    import pydantic
    import pydantic_settings
    import numpy
    import cv2
    import pytest
    import dotenv
    import yaml

    assert pymavlink is not None
    assert fastapi is not None
    assert uvicorn is not None
    assert pydantic is not None
    assert pydantic_settings is not None
    assert numpy is not None
    assert cv2 is not None
    assert pytest is not None
    assert dotenv is not None
    assert yaml is not None
