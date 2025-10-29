import re
import pandas as pd
from .config import file_configs

pattern = r'(\w[\w-]*\[\d+\]|\w[\w-]*),([^,]*)'

def parse_data(data_str, mapping):
    """
    Parse a single string of field values using a regular expression and a field mapping.

    This function finds all matches of the `pattern` in the given `data_str`, then uses
    the provided `mapping` dict to rename fields to the desired column names.

    :param data_str: A string containing comma-separated fields, e.g. "field1,value1,field2,value2".
    :type data_str: str
    :param mapping: A dictionary mapping field names from the raw data to desired column names.
                    For example, {"field1": "my_col1", "field2": "my_col2"}.
    :type mapping: dict

    :return: A dictionary where the keys are the mapped field names and the values are
             the corresponding values parsed from the string.
    :rtype: dict
    """
    matches = re.findall(pattern, data_str)
    parsed_data = {mapping[field]: value for field, value in matches if field in mapping}
    return parsed_data


def handle_acct_modifications(combined_df):
    """
    Process 'ACCT' file type data by splitting and mapping 'field_ref' columns to fill missing values.

    This function splits the `field_ref` column into two parts (acct, currency), fills in
    missing values in 'acct' and 'currency' columns, and returns a tuple of:
    (updated DataFrame, list of columns to exclude later).

    :param combined_df: The combined DataFrame containing columns:
                        ['field_value', 'field_ref', 'modif_time', 'modif_date', 'db_trans_id', 'acct', 'currency'].
    :type combined_df: pd.DataFrame

    :return: A tuple of (updated DataFrame, exclude_columns).
             - updated DataFrame: with 'acct' and 'currency' columns updated from 'field_ref'.
             - exclude_columns: list of columns to exclude from final cleaning steps.
    :rtype: tuple
    """
    field_ref_split = combined_df['field_ref'].apply(lambda x: x.split(',') if pd.notnull(x) else [None, None])
    combined_df['acct'] = combined_df['acct'].fillna(field_ref_split.apply(lambda x: x[0]))
    combined_df['currency'] = combined_df['currency'].fillna(field_ref_split.apply(lambda x: x[1]))
    exclude_columns = ['modif_time', 'modif_date', 'db_trans_id']
    return combined_df, exclude_columns


def handle_loan_modifications(combined_df):
    """
    Process 'LOAN' file type data by splitting and mapping 'field_ref' columns to fill missing values.

    This function splits the `field_ref` column into two parts (contract, cont_code), fills in
    missing values in 'contract' and 'cont_code' columns, and returns a tuple of:
    (updated DataFrame, list of columns to exclude later).

    :param combined_df: The combined DataFrame containing columns:
                        ['field_value', 'field_ref', 'modif_time', 'modif_date', 'db_trans_id', 'contract', 'cont_code'].
    :type combined_df: pd.DataFrame

    :return: A tuple of (updated DataFrame, exclude_columns).
             - updated DataFrame: with 'contract' and 'cont_code' columns updated from 'field_ref'.
             - exclude_columns: list of columns to exclude from final cleaning steps.
    :rtype: tuple
    """
    field_ref_split = combined_df['field_ref'].apply(lambda x: x.split(',') if pd.notnull(x) else [None, None])
    combined_df['contract'] = combined_df['contract'].fillna(field_ref_split.apply(lambda x: x[0]))
    combined_df['cont_code'] = combined_df['cont_code'].fillna(field_ref_split.apply(lambda x: x[1]))
    exclude_columns = ['modif_time', 'modif_date', 'db_trans_id']
    return combined_df, exclude_columns


def handle_loan_acct_modifications(combined_df):
    """
    Process 'LOAN-ACCT' file type data by splitting and mapping 'field_ref' columns to fill missing values.

    This function splits the `field_ref` column into four parts (contract, cont_code, acct_type, since),
    fills in missing values in those columns, and returns a tuple of:
    (updated DataFrame, list of columns to exclude later).

    :param combined_df: The combined DataFrame containing columns:
                        ['field_value', 'field_ref', 'modif_time', 'modif_date', 'db_trans_id',
                         'contract', 'cont_code', 'acct_type', 'since'].
    :type combined_df: pd.DataFrame

    :return: A tuple of (updated DataFrame, exclude_columns).
             - updated DataFrame: with columns updated from 'field_ref'.
             - exclude_columns: list of columns to exclude from final cleaning steps.
    :rtype: tuple
    """
    field_ref_split = combined_df['field_ref'].apply(lambda x: x.split(',') if pd.notnull(x) else [None, None, None, None])
    combined_df['contract'] = combined_df['contract'].fillna(field_ref_split.apply(lambda x: x[0]))
    combined_df['cont_code'] = combined_df['cont_code'].fillna(field_ref_split.apply(lambda x: x[1]))
    combined_df['acct_type'] = combined_df['acct_type'].fillna(field_ref_split.apply(lambda x: x[2]))
    combined_df['since'] = combined_df['since'].fillna(field_ref_split.apply(lambda x: x[3]))
    exclude_columns = ['contract', 'cont_code', 'modif_time', 'modif_date', 'db_trans_id']
    return combined_df, exclude_columns


def handle_cust_ident_modifications(combined_df):
    """
    Process 'CUST-IDENT' file type data by splitting and mapping 'field_ref' columns to fill missing values.

    This function splits the `field_ref` column into three parts (cust_code_type, cust_code, cust_type_num),
    fills in missing values, and returns a tuple of:
    (updated DataFrame, list of columns to exclude later).

    :param combined_df: The combined DataFrame containing columns:
                        ['field_value', 'field_ref', 'modif_time', 'modif_date', 'db_trans_id',
                         'cust_code_type', 'cust_code', 'cust_type_num'].
    :type combined_df: pd.DataFrame

    :return: A tuple of (updated DataFrame, exclude_columns).
             - updated DataFrame: with columns updated from 'field_ref'.
             - exclude_columns: list of columns to exclude from final cleaning steps.
    :rtype: tuple
    """
    field_ref_split = combined_df['field_ref'].apply(lambda x: x.split(',') if pd.notnull(x) else [None, None, None])
    combined_df['cust_code_type'] = combined_df['cust_code_type'].fillna(field_ref_split.apply(lambda x: x[0]))
    combined_df['cust_code'] = combined_df['cust_code'].fillna(field_ref_split.apply(lambda x: x[1]))
    combined_df['cust_type_num'] = combined_df['cust_type_num'].fillna(field_ref_split.apply(lambda x: x[2]))
    exclude_columns = ['cust_code_type', 'cust_id', 'modif_time', 'modif_date', 'db_trans_id']
    return combined_df, exclude_columns


def handle_cust_corp_modifications(combined_df):
    """
    Process 'CUST-CORP' file type data by splitting and mapping 'field_ref' columns to fill missing values.

    This function splits the `field_ref` column into one part (cust_id), fills in missing values,
    and returns a tuple of:
    (updated DataFrame, list of columns to exclude later).

    :param combined_df: The combined DataFrame containing columns:
                        ['field_value', 'field_ref', 'modif_time', 'modif_date', 'db_trans_id',
                         'cust_id'].
    :type combined_df: pd.DataFrame

    :return: A tuple of (updated DataFrame, exclude_columns).
             - updated DataFrame: with 'cust_id' updated from 'field_ref'.
             - exclude_columns: list of columns to exclude from final cleaning steps.
    :rtype: tuple
    """
    field_ref_split = combined_df['field_ref'].apply(lambda x: x.split(',') if pd.notnull(x) else [None])
    combined_df['cust_id'] = combined_df['cust_id'].fillna(field_ref_split.apply(lambda x: x[0]))
    exclude_columns = ['modif_time', 'modif_date', 'db_trans_id']
    return combined_df, exclude_columns


def handle_person_modifications(combined_df):
    """
    Process 'PERSON' file type data by splitting and mapping 'field_ref' columns to fill missing values.

    This function splits the `field_ref` column into one part (person_id), fills in missing values,
    and returns a tuple of:
    (updated DataFrame, list of columns to exclude later).

    :param combined_df: The combined DataFrame containing columns:
                        ['field_value', 'field_ref', 'modif_time', 'modif_date', 'db_trans_id',
                         'person_id'].
    :type combined_df: pd.DataFrame

    :return: A tuple of (updated DataFrame, exclude_columns).
             - updated DataFrame: with 'person_id' updated from 'field_ref'.
             - exclude_columns: list of columns to exclude from final cleaning steps.
    :rtype: tuple
    """
    field_ref_split = combined_df['field_ref'].apply(lambda x: x.split(',') if pd.notnull(x) else [None])
    combined_df['person_id'] = combined_df['person_id'].fillna(field_ref_split.apply(lambda x: x[0]))
    exclude_columns = ['modif_time', 'modif_date', 'db_trans_id']
    return combined_df, exclude_columns


file_type_handlers = {
    'ACCT': handle_acct_modifications,
    'LOAN': handle_loan_modifications,
    'LOAN-ACCT': handle_loan_acct_modifications,
    'CUST-IDENT': handle_cust_ident_modifications,
    'CUST-CORP': handle_cust_corp_modifications,
    'PERSON': handle_person_modifications,
    # Add more file type handlers here if needed
}

def parse_file(df, file_type):
    """
    Parse a DataFrame of raw data for a given file type, applying field mappings and
    optional file-type-specific transformations.

    1. Retrieves the file configuration from `file_configs[file_type]`.
    2. Applies a pattern-based parse to 'field_value' column, mapping raw fields to structured columns.
    3. Concatenates the parsed columns with `field_ref`, `modif_time`, `modif_date`, and `db_trans_id`.
    4. Deduplicates rows, and combines them with an 'empty_df' (predefined structure).
    5. If there is a special handler for the file type in `file_type_handlers`, it is applied.
       This handler may split 'field_ref' into multiple columns.
    6. Drops 'field_ref' and excludes certain columns. Finally, returns a cleaned DataFrame
       with duplicates removed.

    :param df: The DataFrame containing raw data, including 'field_value' and 'field_ref'.
    :type df: pd.DataFrame
    :param file_type: The type of file (e.g., 'ACCT', 'LOAN', etc.), which determines the
                      mapping and optional handling logic.
    :type file_type: str

    :return: A cleaned and structured DataFrame containing parsed columns relevant to the file type.
    :rtype: pd.DataFrame
    """
    config = file_configs[file_type]
    mapping = config['mapping']
    empty_df = config['empty_df']
    
    # Parse each row's field_value into a dict, then convert to DataFrame
    parsed_results = df['field_value'].apply(parse_data, mapping=mapping)
    parsed_df = pd.DataFrame(parsed_results.tolist())

    # Combine with selected columns from df
    combined_df = pd.concat([parsed_df, df[['field_ref', 'modif_time', 'modif_date', 'db_trans_id']]], axis=1)
    combined_df.reset_index(drop=True, inplace=True)
    combined_df.drop_duplicates(inplace=True)

    # Merge with an empty template DataFrame (to ensure all columns exist)
    combined_df = pd.concat([empty_df, combined_df], ignore_index=True)

    # Apply file-type-specific modifications if available
    if file_type in file_type_handlers:
        combined_df, exclude_columns = file_type_handlers[file_type](combined_df)
    else:
        exclude_columns = ['modif_time', 'modif_date', 'db_trans_id']  # or an empty list, as needed

    # Drop 'field_ref' since it has been split out or handled
    combined_df.drop(columns=['field_ref'], inplace=True)

    # Exclude rows that are entirely blank in the included columns
    df_cleaned = combined_df[combined_df.drop(columns=exclude_columns).notna().any(axis=1)]

    # Remove duplicates considering only the relevant columns
    df_cleaned = df_cleaned.drop_duplicates(subset=df_cleaned.columns.difference(exclude_columns))
    df_cleaned.reset_index(drop=True, inplace=True)

    return df_cleaned
