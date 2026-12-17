---
layout: post
title: "Paper at AIMC 2026 and a real-time Neural QDTS synth"
date: 2026-09-01 12:00:00-0400
inline: false
---

Our paper on neural synthesis of Quadratic Difference Tone Spectra (phantom tones the ear perceives but that are absent from the signal) was published at AIMC 2026.
A neural network learns a continuous inverse of the distortion mapping, which makes the technique controllable in real time.
Together with the paper, we released a real-time version for Max and Max for Live.

<div class="publications">

  {% bibliography -f papers -q @*[key=gutierrez_2026_22276311]* %}

</div>

{% assign project = site.posts | where: "title", "Realtime Neural QDTS" | first %}
{% if project %}
  {% include display_post_card.html doc=project %}
{% endif %}
