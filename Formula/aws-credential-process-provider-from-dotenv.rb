class AwsCredentialProcessProviderFromDotenv < Formula
  desc "AWS credential provider from .env files for AWS CLI credential_process"
  homepage "https://github.com/sinofseven/aws-credential-process-provider-from-dotenv"
  version "v0.2.2"
  license "MIT"

  on_macos do
    on_arm do
      url "https://github.com/sinofseven/aws-credential-process-provider-from-dotenv/releases/download/v0.2.2/aws-credential-process-provider-from-dotenv_v0.2.2_aarch64-apple-darwin.zip"
      sha256 "a22b9e9c9d759a69e25d66c0777293f20a12f7a37bc21cb73b7c7974c1c07142"
    end
    on_intel do
      disable! date: "2026-05-15", because: "no x86_64 macOS binary is provided"
    end
  end

  on_linux do
    on_arm do
      url "https://github.com/sinofseven/aws-credential-process-provider-from-dotenv/releases/download/v0.2.2/aws-credential-process-provider-from-dotenv_v0.2.2_aarch64-unknown-linux-musl.zip"
      sha256 "8a90851772026cbd3364b60c1044a3db41abe8748c25e37c0c40e286b0b2f033"
    end
    on_intel do
      url "https://github.com/sinofseven/aws-credential-process-provider-from-dotenv/releases/download/v0.2.2/aws-credential-process-provider-from-dotenv_v0.2.2_x86_64-unknown-linux-musl.zip"
      sha256 "08b7681abebfad646426e751df17c1ecf8079095e203d5c489dee10513056f3f"
    end
  end

  def install
    bin.install "aws-credential-process-provider-from-dotenv"
  end

  test do
    system "#{bin}/aws-credential-process-provider-from-dotenv", "--version"
  end
end
