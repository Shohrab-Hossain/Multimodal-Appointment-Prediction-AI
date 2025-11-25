
"""
    access_s3_bucket Module

    Author: Shohrab Hossain

    Description:
    ------------
        The `access_s3_bucket` module provides utility functions for interacting with Amazon S3 buckets.
        It simplifies the process of reading objects and retrieving metadata from S3 by managing AWS credentials 
        and region configuration internally. The module is designed to be a lightweight and reusable component 
        for applications that need to access files and metadata stored in S3 buckets.

    Functions:
    ----------
        - read_object(bucket_name : str,object_key: str) -> bytes:
            Retrieves the content of a specified object from an Amazon S3 bucket using AWS credentials and region details 
            sourced from environment variables. 

        - get_last_modified(bucket_name : str, object_key: str) -> bytes:
            Retrieves the last modified timestamp of a specified object in an Amazon S3 bucket. 

    Usage:
    -------
        The `access_s3_bucket` module is intended for use in Python applications that need to access and read files 
        or retrieve metadata from Amazon S3. It abstracts the complexity of setting up and managing AWS S3 connections, 
        making it easier to integrate S3 file access and metadata retrieval into your projects. The `read_object` 
        function returns the content of a file as bytes, while `get_last_modified` returns the last modified timestamp.

    Note:
    -----
        Ensure that your environment is properly configured with the necessary AWS credentials and region. 
        The AWS credentials (`AWS_ACCESS_KEY_ID`, `AWS_SECRET_ACCESS_KEY`) and `AWS_REGION` must be set as environment 
        variables for the module to function correctly. Additionally, the `boto3` library must be installed in your environment.
"""




# import libraries
import os
import boto3




# get AWS credentials and region from environment variables
AWS_ACCESS_KEY_ID = os.getenv("AWS_ACCESS_KEY_ID")
AWS_SECRET_ACCESS_KEY = os.getenv("AWS_SECRET_ACCESS_KEY")

# Exists on all lambda aws functions
AWS_REGION = os.getenv("AWS_REGION") 


# defining the bucket name
BUCKET_NAME = 'ml-server-storage'

# specify the sub-directory in the S3 bucket
BASE_DIRECTORY = "version_1.0.0"




# function to read file from S3 bucket
def read_object(
        bucket_name: str,
        object_key: str
    ) -> bytes:
    
    """
        Retrieve an object from an S3 bucket as bytes.

        This function fetches the content of a specified object from an Amazon S3 bucket, using AWS credentials 
        and region information sourced from environment variables. The object is identified by a combination of 
        the provided `bucket_name` and `object_key`.

        Parameters:
        -----------
            bucket_name : str
                The subdirectory within the S3 bucket where the object is located.
            object_key : str
                The path (key) of the object within the specified subdirectory in the S3 bucket.

        Returns:
        --------
            bytes
                The content of the S3 object in byte format.

        Example:
        --------
            >>> content = read_object('data/files', 'myfile.txt')
            >>> print(content)
            b'file content as bytes'
    """

    # create a session with explicit credentials
    if AWS_ACCESS_KEY_ID:
        s3 = boto3.client(
            's3',
            aws_access_key_id = AWS_ACCESS_KEY_ID,  # aws access key id from environment variables
            aws_secret_access_key = AWS_SECRET_ACCESS_KEY,  # aws secret access key from environment variables
            region_name = AWS_REGION  # aws region from environment variables
        )
    else:
        s3 = boto3.client('s3', region_name = AWS_REGION)

    
    # construct the full object path
    # note: avoid using os.path.join() as it is not compatible with s3 object keys
    object_key = f"{BASE_DIRECTORY}/{bucket_name}/{object_key}"
    
    # get the object from the s3 bucket
    response = s3.get_object(Bucket=BUCKET_NAME, Key=object_key)
    
    # read the content of the object
    content = response['Body'].read()

    return content




# function to read the last_modified timestamp of specified file from S3 bucket
def get_last_modified(
        bucket_name: str,
        object_key: str
    ) -> bytes:
    
    """
        Retrieve the last modified timestamp of an object in an S3 bucket.

        This function retrieves the last modified timestamp of a specified object from an Amazon S3 bucket.
        It uses AWS credentials and region details sourced from environment variables.
        The object is identified by the combination of the provided `bucket_name` and `object_key`.

        Parameters:
        -----------
            bucket_name : str
                The subdirectory within the S3 bucket where the object is located.
            object_key : str
                The key (path) of the object within the specified subdirectory in the S3 bucket.

        Returns:
        --------
            datetime
                The last modified timestamp of the S3 object, returned as a `datetime` object.

        Example:
        --------
        >>> last_modified = get_last_modified('data/files', 'myfile.txt')
        >>> print(last_modified)
        2024-09-04 12:34:56+00:00
    """


    # initialize an s3 client with aws credentials and region from environment variables
    if AWS_ACCESS_KEY_ID:
        s3 = boto3.client(
            's3',
            aws_access_key_id = AWS_ACCESS_KEY_ID,  # aws access key id from environment variables
            aws_secret_access_key = AWS_SECRET_ACCESS_KEY,  # aws secret access key from environment variables
            region_name = AWS_REGION  # aws region from environment variables
        )
    else:
        s3 = boto3.client('s3', region_name = AWS_REGION)

    # construct the object path by prepending a sub-directory
    # note: avoid using os.path.join() as it is not compatible with s3 object keys
    object_key = f"{BASE_DIRECTORY}/{bucket_name}/{object_key}"

    # get metadata of the object to retrieve its last modified timestamp
    response = s3.head_object(Bucket=BUCKET_NAME, Key=object_key)
    last_modified = response['LastModified']

    return last_modified
