# -*- coding: utf-8 -*-

""" """

from simplegmail.query import construct_query

from gmail_client.auth import get_gmail_client


def fetch_newsletters():
    gmail = get_gmail_client()

    query = construct_query(newer_than=(30, "day"))

    messages = gmail.get_messages(query=query)
    return messages
