---
layout: post
title: "New release: Real-time Fractional Fourier Transform (FRFT) for Max and Max for Live"
date: 2026-05-05 12:00:00-0400
inline: false
---

Together with [Esteban Gutiérrez](https://cordutie.github.io/), I released real-time versions of his FRFT-based synthesis for Max and Max for Live.
They let you synthesize and process sound in the intermediate time–frequency domains of the fractional Fourier transform, live.

{% assign project = site.posts | where: "title", "Real-time Fractional Fourier Transform (FRFT)" | first %}
{% if project %}
  {% include display_post_card.html doc=project %}
{% endif %}
