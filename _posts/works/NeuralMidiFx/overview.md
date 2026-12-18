
`NeuralMidiFx` is a wrapper template that simplifies the deployment of neural networks as VST3 plugins.
The wrapper is built on the [JUCE](https://juce.com/) framework and uses the [PyTorch C++ API](https://pytorch.org/cppdocs/).

<img src="/assets/dev-resources/NeuralMidiFx/nmfx.png" alt="NeuralMidiFx architecture" width="80%">

This project was presented at [AIMC 2023](https://aimc2023.pubpub.org/pub/givwzz98).

{: .note }
> **Note:** The following content corresponds to the first release. The wrapper has been updated since the conference.
> For the latest release, visit the [project page](https://neuralmidifx.github.io).

{: .note }
> **Maintenance:** NeuralMidiFx is no longer actively maintained. It was built before AI coding assistants became common, to spare developers the boilerplate of deploying models in plugins. Today, these assistants can generate much of that code for a specific model. The architecture remains a useful reference: real-time-safe, multi-threaded inference that keeps model computation off the audio thread.

## AIMC 2023 Content

- [Presentation Slides]({{ site.url }}/assets/dev-resources/NeuralMidiFx/AIMC2023Slides.pdf)
- [Poster]({{ site.url }}/assets/dev-resources/NeuralMidiFx/AIMC2023Poster.pdf)
- [Paper](https://aimc2023.pubpub.org/pub/givwzz98/draft?access=mxqkwrij)

## Tutorials

A number of tutorials are available [here](https://neuralmidifx.github.io/tutorials).
