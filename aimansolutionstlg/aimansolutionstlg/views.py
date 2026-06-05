from django.http import HttpResponse

# Navigation bar ka common HTML menu code
MENU_HTML = """
    <hr>
    <nav>
        <a href="/">Home</a> | 
        <a href="/about/">About Me</a> | 
        <a href="/contact/">Contact Us</a> | 
        <a href="/tools/">Tools</a> | 
        <a href="/blogs/">Blogs</a>
    </nav>
"""


def home(request):
    return HttpResponse("<h1>Home Page</h1><p>meri jango pehli line chal gye ha</p>")

def contact_us(request):
    return HttpResponse("<h1>Contact Us</h1><p>Welcome to the Contact Us page!</p>")

def about_me(request):
    return HttpResponse("<h1>About Me</h1><p>Welcome to the About Me page!</p>")

def tools(request):
    return HttpResponse("<h1>Tools</h1><p>Welcome to the Tools page!</p>")

def blogs(request):
    return HttpResponse("<h1>Blogs</h1><p>Welcome to the Blogs page!</p>")

