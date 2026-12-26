"""API description of this add-on, read by ta_core."""
ADDON = "TA-backstage_for_splunk"
ROOT = "ta_backstage_for_splunk"
STREAMS = {'backstage_s3': {'sourcetype': 'backstage:audit',
                  's3_endpoint': '',
                  'spec': {'handler': 's3', 'format': 'auto', 'time': 'timestamp'}}}
