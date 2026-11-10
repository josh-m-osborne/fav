class Fav < Formula
  include Language::Python::Virtualenv

  desc "Read-only, spend-capped command-line for X, built for agents"
  homepage "https://github.com/powerful-user/fav"
  url "https://files.pythonhosted.org/packages/6f/0d/94247ed2673f685e8a349f69672403bc5a3eca8896f4204383a8e51cccfd/fav-0.1.0a1.tar.gz"
  sha256 "fbd4445396c6847ff55541063d02d1eada116ea80063b19d6917a2021a0055c2"
  license "MIT"

  depends_on "python@3.14"

  def install
    virtualenv_install_with_resources
  end

  test do
    assert_match "fav #{version}", shell_output("#{bin}/fav --version")
    assert_match "X_CONFIG", shell_output("#{bin}/fav bookmarks list --json", 1)
  end
end
