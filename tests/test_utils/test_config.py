from utils.config import Config


def test_config():

    attr_list = [
        'source_type',
        'input_dir', 
        'test_data_dir',
        'output_dir',
        'log_dir', 
        'log_file', 
        'log_test_file', 
        'log_level', 
        'log_format', 
        'mail_username',
        'mail_password' 
    ]

    config = Config()

    assert all(hasattr(config, attr) for attr in attr_list)