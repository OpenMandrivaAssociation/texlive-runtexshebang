%global tl_name runtexshebang
%global tl_revision 68882
%global tl_bin_links runtexshebang:%{_texmfdistdir}/scripts/runtexshebang/runtexshebang.lua

Name:		texlive-%{tl_name}
Epoch:		1
Version:	0.5
Release:	%{tl_revision}.1
Summary:	A Lua script running LaTeX document files with TeX-style shebang
Group:		Publishing
URL:		https://www.ctan.org/tex-archive/support/runtexshebang
License:	mit
Source0:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/runtexshebang.r%{tl_revision}.tar.xz
Source1:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/runtexshebang.doc.r%{tl_revision}.tar.xz
BuildArch:	noarch
BuildSystem:	texlive
Requires:	texlive(runtexshebang.bin)
Provides:	texlive(%{tl_name}) = %{tl_revision}
Provides:	texlive(%{tl_name}.bin) = %{tl_revision}
Provides:	texlive-%{tl_name}.bin = %{EVRD}

%description
In short, a TeX-style shebang (%#!) is a special kind of TeX comment
that you include in your TeX/LaTeX document file to tell the operating
system's shell how to run the file for the rest of the file: %#!lualatex
foo.tex \documentclass{article} \begin{document} Hello, {\LaTeX} World!
Happy {\TeX}ing. \end{document} If you are using a TeX-style shebang, it
must appear on the line that matched 20 lines or less in your LaTeX
document, and it has to start with a TeX comment symbol (%) followed by
a hash sign (#) and an exclamation mark (!), colloquially known as the
bang, hence the name shebang for TeX/LaTeX.

