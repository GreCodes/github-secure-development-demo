# Architecture

## Overview

Acme Payments is a simple Python application that
uses PostgreSQL to store customer information.

GitHub is used for source code management and
development collaboration.

## Application

The Python application connects to PostgreSQL
and retrieves customer information.

Parameterized queries are used to help prevent
SQL injection vulnerabilities.

## Automated Testing

pytest is used to test the application's behaviour.

GitHub Actions can automatically run these tests
when code is pushed to the repository or a pull
request is created.

## Security Analysis

GitHub CodeQL analyses the application's source
code to identify potential security vulnerabilities.

CodeQL results can be displayed in GitHub's
code scanning interface.

## Development Workflow

1. A developer makes changes to the application.
2. The changes are pushed to GitHub.
3. GitHub Actions runs automated tests.
4. CodeQL analyses the source code.
5. Developers review and address reported issues.