import os
import pandas as pd

db_url = {
    'port': os.getenv('DB_PORT'),
    'database': os.getenv('POSTGRES_DB'),
    'drivername': 'postgresql',
    'username': os.getenv('POSTGRES_USER'),
    'password': os.getenv('POSTGRES_PASSWORD'),
    'host': os.getenv('DB_HOST'),
}

db_url2 = {
    'port': os.getenv('DB_PORT'),
    'database': os.getenv('POSTGRES_DB_OLD'),
    'drivername': 'postgresql',
    'username': os.getenv('POSTGRES_USER'),
    'password': os.getenv('POSTGRES_PASSWORD'),
    'host': os.getenv('DB_HOST_OLD'),
}

schema = os.getenv('DB_SCHEMA_FROM')
schema_to = os.getenv('DB_SCHEMA_TO')
table_from = os.getenv('DB_TABLE_FROM')

file_configs = {
    'ACCT': {
        'table': os.getenv('DB_TABLE_TO_ACCT'),
        'empty_df': pd.DataFrame(columns=[
            'acct', 'currency', 'open_date', 'bal_acct', 'side', 'cust_cat',
            'cust_id', 'close_date', 'user_id', 'contract', 'misc1', 'misc2',
            'kau_id', 'acct_status', 'check_op', 'last_date', 'branch_id',
            'acct_cat', 'rate_type', 'contr_acct', 'class_code', 'details',
            'filial_id', 'number_', 'modif_time', 'modif_date','db_trans_id'
        ]),
        'mapping': {
            'ACCT': 'acct',
            'CURRENCY': 'currency',
            'OPEN-DATE': 'open_date',
            'BAL-ACCT': 'bal_acct',
            'SIDE': 'side',
            'CUST-CAT': 'cust_cat',
            'CUST-ID': 'cust_id',
            'CLOSE-DATE': 'close_date',
            'USER-ID': 'user_id',
            'CONTRACT': 'contract',
            'MISC[1]': 'misc1',
            'MISC[2]': 'misc2',
            'KAU-ID': 'kau_id',
            'ACCT-STATUS': 'acct_status',
            'CHECK-OP': 'check_op',
            'LAST-DATE': 'last_date',
            'BRANCH-ID': 'branch_id',
            'ACCT-CAT': 'acct_cat',
            'RATE-TYPE': 'rate_type',
            'CONTR-ACCT': 'contr_acct',
            'CLASS-CODE': 'class_code',
            'DETAILS': 'details',
            'FILIAL-ID': 'filial_id',
            'NUMBER': 'number_'
        }
    },
    'LOAN': {
        'table': os.getenv('DB_TABLE_TO_LOAN'),
        'empty_df': pd.DataFrame(columns=[
            'close_date', 'cust_cat', 'cust_id', 'end_date', 'open_date', 'contract',
            'since', 'l_int_date', 'warr_cat', 'warr_id', 'comment_', 'risk', 'interest1',
            'interest2', 'interest3', 'interest4', 'interest5', 'interest6', 'interest7',
            'interest8', 'interest9', 'interest10', 'gr_riska', 'user_id', 'flag_acsept',
            'nstr', 'loan_work', 'currency', 'cont_code', 'cont_cli', 'user_o1', 'user_o2',
            'user_o3', 'user_o4', 'user_o5', 'cont_type', 'op_kind', 'class_code', 'loan_status',
            'prolong', 'op_template', 'sec_code', 'doc_num', 'trade_num', 'reg_num', 'conf_date',
            'deal_type', 'branch_id', 'trade_sys', 'open_time', 'parent_contract', 'parent_cont_code',
            'alt_contract', 'filial_id', 'doc_ref', 'row_id', 'modif_time', 'modif_date','db_trans_id'
        ]),
        'mapping': {
            'CLOSE-DATE': 'close_date',
            'CUST-CAT': 'cust_cat',
            'CUST-ID': 'cust_id',
            'END-DATE': 'end_date',
            'OPEN-DATE': 'open_date',
            'CONTRACT': 'contract',
            'SINCE': 'since',
            'L-INT-DATE': 'l_int_date',
            'WARR-CAT': 'warr_cat',
            'WARR-ID': 'warr_id',
            'COMMENT': 'comment_',
            'RISK': 'risk',
            'INTEREST[1]': 'interest1',
            'INTEREST[2]': 'interest2',
            'INTEREST[3]': 'interest3',
            'INTEREST[4]': 'interest4',
            'INTEREST[5]': 'interest5',
            'INTEREST[6]': 'interest6',
            'INTEREST[7]': 'interest7',
            'INTEREST[8]': 'interest8',
            'INTEREST[9]': 'interest9',
            'INTEREST[10]': 'interest10',
            'GR-RISKA': 'gr_riska',
            'USER-ID': 'user_id',
            'FLAG-ACSEPT': 'flag_acsept',
            'NSTR': 'nstr',
            'LOAN-WORK': 'loan_work',
            'CURRENCY': 'currency',
            'CONT-CODE': 'cont_code',
            'CONT-CLI': 'cont_cli',
            'USER-O[1]': 'user_o1',
            'USER-O[2]': 'user_o2',
            'USER-O[3]': 'user_o3',
            'USER-O[4]': 'user_o4',
            'USER-O[5]': 'user_o5',
            'CONT-TYPE': 'cont_type',
            'OP-KIND': 'op_kind',
            'CLASS-CODE': 'class_code',
            'LOAN-STATUS': 'loan_status',
            'PROLONG': 'prolong',
            'OP-TEMPLATE': 'op_template',
            'SEC-CODE': 'sec_code',
            'DOC-NUM': 'doc_num',
            'TRADE-NUM': 'trade_num',
            'REG-NUM': 'reg_num',
            'CONF-DATE': 'conf_date',
            'DEAL-TYPE': 'deal_type',
            'BRANCH-ID': 'branch_id',
            'TRADE-SYS': 'trade_sys',
            'OPEN-TIME': 'open_time',
            'PARENT-CONTRACT': 'parent_contract',
            'PARENT-CONT-CODE': 'parent_cont_code',
            'ALT-CONTRACT': 'alt_contract',
            'FILIAL-ID': 'filial_id',
            'DOC-REF': 'doc_ref',
            'ROW-ID': 'row_id'
        }
    },
    'LOAN-ACCT': {
        'table': os.getenv('DB_TABLE_TO_LOAN_ACCT'),
        'empty_df': pd.DataFrame(columns=[
            'contract', 'cont_code', 'acct_type', 'acct', 'currency', 'since'
        ]),
        'mapping': {
            'CONTRACT': 'contract',
            'CONT-CODE': 'cont_code',
            'ACCT-TYPE': 'acct_type',
            'ACCT': 'acct',
            'CURRENCY': 'currency',
            'SINCE': 'since',
        }
    },
    'CUST-IDENT': {
        'table': os.getenv('DB_TABLE_TO_CUST_IDENT'),
        'empty_df': pd.DataFrame(columns=[
            'cust_code_type', 'cust_code', 'cust_type_num', 'cust_cat', 'cust_id', 'open_date', 'close_date', 'issue', 'class_code', 'ident_status'
        ]),
        'mapping': {
            'CUST-CODE-TYPE': 'cust_code_type',
            'CUST-CODE': 'cust_code',
            'CUST-TYPE-NUM': 'cust_type_num',
            'CUST-CAT': 'cust_cat',
            'CUST-ID': 'cust_id',
            'OPEN-DATE': 'open_date',
            'CLOSE-DATE': 'close_date',
            'ISSUE': 'issue',
            'CLASS-CODE': 'class_code',
            'IDENT-STATUS': 'ident_status',
        }
    },
    'CUST-CORP': {
        'table': os.getenv('DB_TABLE_TO_CUST_CORP'),
        'empty_df': pd.DataFrame(columns=[
            'cust_id', 'cust_stat', 'name_corp', 'addr_of_low1', 'addr_of_low2', 'fax', 'stamp1', 'stamp2', 'stamp3', 'stamp4', 'stamp5', 'stamp6', 
            'addr_of_post1', 'addr_of_post2', 'name_short', 'inn', 'okpo', 'kopf', 'okonx', 'coato', 'country_id', 'benacct', 'last_date', 'date_in', 
            'date_out', 'corr_acct', 'tax_insp', 'bank_code', 'bank_code_type', 'class_code', 'cust_status'
        ]),
        'mapping': {
            'CUST-ID': 'cust_id',
            'CUST-STAT': 'cust_stat',
            'NAME-CORP': 'name_corp',
            'ADDR-OF-LOW[1]': 'addr_of_low1',
            'ADDR-OF-LOW[2]': 'addr_of_low2',
            'FAX': 'fax',
            'STAMP[1]': 'stamp1',
            'STAMP[2]': 'stamp2',
            'STAMP[3]': 'stamp3',
            'STAMP[4]': 'stamp4',
            'STAMP[5]': 'stamp5',
            'STAMP[6]': 'stamp6',
            'ADDR-OF-POST[1]': 'addr_of_post1',
            'ADDR-OF-POST[2]': 'addr_of_post2',
            'NAME-SHORT': 'name_short',
            'INN': 'inn',
            'OKPO': 'okpo',
            'KOPF': 'kopf',
            'OKONX': 'okonx',
            'COATO': 'coato',
            'COUNTRY-ID': 'country_id',
            'BENACCT': 'benacct',
            'LAST-DATE': 'last_date',
            'DATE-IN': 'date_in',
            'DATE-OUT': 'date_out',
            'CORR-ACCT': 'corr_acct',
            'TAX-INSP': 'tax_insp',
            'BANK-CODE': 'bank_code',
            'BANK-CODE-TYPE': 'bank_code_type',
            'CLASS-CODE': 'class_code',
            'CUST-STATUS': 'cust_status'
        }
    },
    'PERSON': {
        'table': os.getenv('DB_TABLE_TO_PERSON'),
        'empty_df': pd.DataFrame(columns=[
            'person_id', 'name_last', 'first_names', 'signature1', 'signature2', 'signature3', 'signature4', 'address1', 'address2', 'phone1', 'phone2', 
            'fax', 'country_id', 'document', 'document_id', 'benacct', 'corr_acct', 'bank_code', 'bank_code_type', 'last_date', 'tax_insp', 'inn', 'issue', 
            'birthday', 'gender', 'class_code', 'date_in', 'date_out', 'pers_status'
        ]),
        'mapping': {
            'PERSON-ID': 'person_id',
            'NAME-LAST': 'name_last',
            'FIRST-NAMES': 'first_names',
            'SIGNATURE[1]': 'signature1',
            'SIGNATURE[2]': 'signature2',
            'SIGNATURE[3]': 'signature3',
            'SIGNATURE[4]': 'signature4',
            'ADDRESS[1]': 'address1',
            'ADDRESS[2]': 'address2',
            'PHONE[1]': 'phone1',
            'PHONE[2]': 'phone2',
            'FAX': 'fax',
            'COUNTRY-ID': 'country_id',
            'DOCUMENT': 'document',
            'DOCUMENT-ID': 'document_id',
            'BENACCT': 'benacct',
            'CORR-ACCT': 'corr_acct',
            'BANK-CODE': 'bank_code',
            'BANK-CODE-TYPE': 'bank_code_type',
            'LAST-DATE': 'last_date',
            'TAX-INSP': 'tax_insp',
            'INN': 'inn',
            'ISSUE': 'issue',
            'BIRTHDAY': 'birthday',
            'GENDER': 'gender',
            'CLASS-CODE': 'class_code',
            'DATE-IN': 'date_in',
            'DATE-OUT': 'date_out',
            'PERS-STATUS': 'pers_status'
        }
    },
    # Add more file types here
}