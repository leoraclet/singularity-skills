{
  description = "Singularity Skills: a curated, verified library of Agent Skills (EN/FR)";

  inputs.nixpkgs.url = "github:NixOS/nixpkgs/nixos-26.11";

  outputs =
    { self, nixpkgs }:
    let
      systems = [
        "x86_64-linux"
        "aarch64-linux"
        "x86_64-darwin"
        "aarch64-darwin"
      ];
      forAllSystems = f: nixpkgs.lib.genAttrs systems (system: f nixpkgs.legacyPackages.${system});
      # Everything the tooling and the docs' commands use: the tools are stdlib-only Python;
      # gh checks GitHub repos in `make links`; curl/jq/ripgrep are used in link and content checks.
      tools =
        pkgs: with pkgs; [
          python3
          gnumake
          git
          gh
          curl
          jq
          ripgrep
        ];
    in
    {
      devShells = forAllSystems (pkgs: {
        default = pkgs.mkShell {
          packages = tools pkgs;
          shellHook = ''
            echo "singularity-skills dev shell: run 'make' to list tasks"
          '';
        };
      });

      # `nix flake check` runs the offline CI checks in the sandbox.
      checks = forAllSystems (pkgs: {
        default = pkgs.runCommand "skills-check" { nativeBuildInputs = [ pkgs.python3 ]; } ''
          cp -r ${self} src && chmod -R u+w src && cd src
          python3 tools/skills.py validate
          python3 tools/skills.py test
          python3 tools/verify.py test
          python3 tools/verify.py triggers
          touch $out
        '';
      });

      formatter = forAllSystems (pkgs: pkgs.nixfmt);
    };
}
