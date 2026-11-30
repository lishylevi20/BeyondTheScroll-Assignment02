% beyondscroll.cls: editorial report class for "Beyond the Scroll".
% Command help: docs/CLS_DOCUMENTATION.md · history: docs/CLS_CHANGELOG.md · build: scripts/build.ps1
\NeedsTeXFormat{LaTeX2e}
\ProvidesClass{beyondscroll}[2026/11/30 v0.5.3 Beyond the Scroll editorial class]
\listfiles

\newif\ifbsc@bidi
\DeclareOption{english}{\bsc@bidifalse}
\DeclareOption{bidi}{\bsc@biditrue}
\DeclareOption*{\PassOptionsToClass{\CurrentOption}{report}}
\ExecuteOptions{english}
\ProcessOptions\relax
\LoadClass[a4paper,11pt,oneside,openany]{report}

\ifbsc@bidi
  \ClassError{beyondscroll}{The bidi layer is not part of this version}
    {It arrives with bsc-bidi (CLS stage 2). Use the english option.}
\fi

\RequirePackage{bsc-repro}
\RequirePackage{bsc-colors}
\RequirePackage{bsc-fonts}
\RequirePackage{bsc-layout}
\RequirePackage{bsc-floats}
\RequirePackage{bsc-boxes}
\RequirePackage{bsc-code}
\RequirePackage{bsc-cover}
\endinput
