from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeFinding(str, Enum):
    """The type of the finding."""

    SENSITIVE_DATA_S3_OBJECT_MULTIPLE = "SensitiveData:S3Object/Multiple"
    SENSITIVE_DATA_S3_OBJECT_FINANCIAL = "SensitiveData:S3Object/Financial"
    SENSITIVE_DATA_S3_OBJECT_PERSONAL = "SensitiveData:S3Object/Personal"
    SENSITIVE_DATA_S3_OBJECT_CREDENTIALS = "SensitiveData:S3Object/Credentials"
    SENSITIVE_DATA_S3_OBJECT_CUSTOM_IDENTIFIER = "SensitiveData:S3Object/CustomIdentifier"
    POLICY_IAM_USER_S3_BUCKET_PUBLIC = "Policy:IAMUser/S3BucketPublic"
    POLICY_IAM_USER_S3_BUCKET_SHARED_EXTERNALLY = "Policy:IAMUser/S3BucketSharedExternally"
    POLICY_IAM_USER_S3_BUCKET_REPLICATED_EXTERNALLY = "Policy:IAMUser/S3BucketReplicatedExternally"
    POLICY_IAM_USER_S3_BUCKET_ENCRYPTION_DISABLED = "Policy:IAMUser/S3BucketEncryptionDisabled"
    POLICY_IAM_USER_S3_BLOCK_PUBLIC_ACCESS_DISABLED = "Policy:IAMUser/S3BlockPublicAccessDisabled"
    POLICY_IAM_USER_S3_BUCKET_SHARED_WITH_CLOUD_FRONT = "Policy:IAMUser/S3BucketSharedWithCloudFront"

    __str__ = str.__str__


TypeFindingOrStr: TypeAlias = Annotated[TypeFinding | str, open_enum_validator(TypeFinding)]
