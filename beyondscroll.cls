% beyondscroll.cls: editorial report class for "Beyond the Scroll".
% Command help: docs/CLS_DOCUMENTATION.md · history: docs/CLS_CHANGELOG.md · build: scripts/build.ps1
\NeedsTeXFormat{LaTeX2e}
\ProvidesClass{beyondscroll}[2026/12/01 v1.2.0 Beyond the Scroll editorial class]
\listfiles

\newif\ifbsc@bidi
\DeclareOption{english}{\bsc@bidifalse}
\DeclareOption{bidi}{\bsc@biditrue}
\DeclareOption*{\PassOptionsToClass{\CurrentOption}{report}}
\ExecuteOptions{english}
\ProcessOptions\relax
\LoadClass[a4paper,11pt,oneside,openany]{report}


\RequirePackage{bsc-repro}
\RequirePackage{bsc-colors}
\RequirePackage{bsc-fonts}
\ifbsc@bidi\RequirePackage{bsc-bidi}\fi% before biblatex and hyperref, which look for babel
\RequirePackage{bsc-layout}
\RequirePackage{bsc-floats}
\RequirePackage{bsc-boxes}
\RequirePackage{bsc-code}
\RequirePackage{bsc-cover}
\endinput
