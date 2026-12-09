---
layout: default
title: About
permalink: /about/
---
<section class="about">
<div class="about-photo"><img src="{{ '/assets/portrait.jpg' | relative_url }}" alt="Portrait"></div>
<div class="about-text" markdown="1">

I'm Jessica, a graphic designer currently based in Chicago. I grew up in Fargo, North Dakota. I enjoy finding different ways to push creative boundaries and tell stories through color and design.

When I am not designing, you can find me working on beaded crafts, photography, or watching videos on different types of food.

### Services
Graphic design · Illustration · Photography

### Contact
<a href="mailto:{{ site.email }}">{{ site.email }}</a>{% if site.phone != "" %}<br><a href="tel:{{ site.phone | replace: ".", "" }}">{{ site.phone }}</a>{% endif %}{% if site.instagram != "" %}<br><a href="https://instagram.com/{{ site.instagram }}">Instagram</a>{% endif %}<br>
{{ site.location }}

</div>
</section>
