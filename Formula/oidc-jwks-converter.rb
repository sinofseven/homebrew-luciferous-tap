class OidcJwksConverter < Formula
  desc "CLI tool to extract and convert OIDC public keys to PEM certificate format"
  homepage "https://github.com/sinofseven/oidc-jwks-converter"
  version "v0.2.3"
  license "MIT"

  on_macos do
    on_arm do
      url "https://github.com/sinofseven/oidc-jwks-converter/releases/download/v0.2.3/oidc-jwks-converter_v0.2.3_aarch64-apple-darwin.zip"
      sha256 "52547642776ae50d09d929fccf1d5c0ea9352a8d973eac96c93d44817e62b0b1"
    end
    on_intel do
      disable! date: "2026-05-15", because: "no x86_64 macOS binary is provided"
    end
  end

  on_linux do
    on_arm do
      url "https://github.com/sinofseven/oidc-jwks-converter/releases/download/v0.2.3/oidc-jwks-converter_v0.2.3_aarch64-unknown-linux-musl.zip"
      sha256 "1e1245a11a6344f1e84a92d75af0b4ec37f14b2a43b1a9af68439179272aa631"
    end
    on_intel do
      url "https://github.com/sinofseven/oidc-jwks-converter/releases/download/v0.2.3/oidc-jwks-converter_v0.2.3_x86_64-unknown-linux-musl.zip"
      sha256 "230a5921f5085fa701d167ff457757dba385fe40472612cdd6638bf05615f666"
    end
  end

  def install
    bin.install "oidc-jwks-converter"
  end

  test do
    system "#{bin}/oidc-jwks-converter", "--version"
  end
end
