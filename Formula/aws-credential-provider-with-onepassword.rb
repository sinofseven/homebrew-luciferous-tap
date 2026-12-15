class AwsCredentialProviderWithOnepassword < Formula
  desc "Provides AWS credentials stored in 1Password via credential_process"
  homepage "https://github.com/sinofseven/aws-credential-provider-with-onepassword"
  version "v0.1.0"
  license "MIT"

  on_macos do
    on_arm do
      url "https://github.com/sinofseven/aws-credential-provider-with-onepassword/releases/download/v0.1.0/aws-credential-provider-with-onepassword_v0.1.0_aarch64-apple-darwin.zip"
      sha256 "55bb4d40836f67da535a432cf4c3eb588caab2ed0c6a9023fb0f755f26f66271"
    end
    on_intel do
      disable! date: "2026-05-15", because: "no x86_64 macOS binary is provided"
    end
  end

  on_linux do
    on_arm do
      url "https://github.com/sinofseven/aws-credential-provider-with-onepassword/releases/download/v0.1.0/aws-credential-provider-with-onepassword_v0.1.0_aarch64-unknown-linux-gnu.zip"
      sha256 "6fafe8e5682145c923ca2652fcf0ab5c247d1221c41e8c9c75c840c9ec9da2d3"
    end
    on_intel do
      url "https://github.com/sinofseven/aws-credential-provider-with-onepassword/releases/download/v0.1.0/aws-credential-provider-with-onepassword_v0.1.0_x86_64-unknown-linux-gnu.zip"
      sha256 "2a5363062dc8f5b29bd9ff04245787967393d5ec2ed48d0453016d399f1a2a8a"
    end
  end

  def install
    bin.install "aws-credential-provider-with-onepassword"
  end

  test do
    system "#{bin}/aws-credential-provider-with-onepassword", "--version"
  end
end
