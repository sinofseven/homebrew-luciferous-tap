class RtidCli < Formula
  desc "This is CLI Tool for generating Reversed Timestamp ID."
  homepage "https://github.com/sinofseven/rtid-cli"
  version "v0.2.2"
  license "MIT"

  on_macos do
    on_arm do
      url "https://github.com/sinofseven/rtid-cli/releases/download/v0.2.2/rtid_v0.2.2_aarch64-apple-darwin.zip"
      sha256 "438f5731c1ddd42debbfdce0bdea1dc9251116614835ac226879694d02122ecc"
    end
    on_intel do
      disable! date: "2026-05-15", because: "no x86_64 macOS binary is provided"
    end
  end

  on_linux do
    on_arm do
      url "https://github.com/sinofseven/rtid-cli/releases/download/v0.2.2/rtid_v0.2.2_aarch64-unknown-linux-musl.zip"
      sha256 "e65fa44d46e3bd7cebf8c58c7836be825b2f99bbc022dc1f74c8f08abeab301b"
    end
    on_intel do
      url "https://github.com/sinofseven/rtid-cli/releases/download/v0.2.2/rtid_v0.2.2_x86_64-unknown-linux-musl.zip"
      sha256 "8316407f182080f008e18f4b220ac7e8685e3edd6c3c45a668a85208eccced49"
    end
  end

  def install
    bin.install "rtid"
  end

  test do
    system "#{bin}/rtid", "--version"
  end
end
