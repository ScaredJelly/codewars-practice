"""
Write a function that when given a URL as a string, parses out just the domain name and returns it as a string.

For example:

* url = "http://github.com/carbonfive/raygun" -> domain name = "github"
* url = "http://www.zombie-bites.com"         -> domain name = "zombie-bites"
* url = "https://www.cnet.com"                -> domain name = cnet"
"""


def domain_name(url):
    print(url.split("."))
    parsed = url.split('.')
    if parsed[0][:3] == 'htt':
        if parsed[0].split("//")[1] == 'www': return parsed[1]
        if 'https' in parsed[0]:
            parsed[0] = parsed[0][8:]
        return parsed[0]
    if parsed[0][:3] == 'www':
        return parsed[1]
    return parsed[0]


print(domain_name("http://www.codewars.com/kata/"))