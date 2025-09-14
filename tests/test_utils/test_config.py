from tests.helpers import MockConfig


def test_config():

    config = MockConfig()

    attr_list = [
        'source_type',
        'processing_mode',
        'input_dir', 
        'test_data_dir',
        'output_dir',
        'log_dir', 
        'log_file', 
        'log_test_file', 
        'log_level', 
        'log_format', 
        'mail_host',
        'mail_username',
        'mail_password' 
    ]

    assert all(hasattr(config, attr) for attr in attr_list)