<#
.SYNOPSIS
PowerShell runner for standalone skill repository pmg-notification-fatigue-governance.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/pmg-notification-fatigue-governance'
)

$ErrorActionPreference = 'Stop'
$SkillId = '271'
$SkillSlug = 'pmg-notification-fatigue-governance'
$RepoUrl = 'https://github.com/vbc-official/pmg-notification-fatigue-governance.git'

$RequiredInputs = @(
    @{ Field = 'Current Notification Inventory'; Detail = 'List of existing triggers across Email, Mobile Push, In-App, and Slack/Webhook channels.' },
    @{ Field = 'Engagement & Opt-Out Metrics'; Detail = 'Open/click rates, mute/unsubscribe rates, and OS-level push permission revoke rates.' },
    @{ Field = 'Product Workflows & Personas'; Detail = 'Key user roles (admin vs. daily collaborator) and their tolerance for interruptions.' },
    @{ Field = 'Technical Capabilities'; Detail = 'Availability of digest queuing, timezone/quiet-hours data, and preference storage.' }
)
$Checklist = @(
    'Audited notification inventory with CTR, volume, and prune/downgrade decisions.',
    '4-tier Urgency-to-Channel routing matrix (P0-P3).',
    'Batching, debounce, daily cap, and quiet-hours specification.',
    'Topic-based preference center design and PRD governance checklist.'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Preventing User Notification Fatigue with Priority and Digest Rules'
            Category = 'Product Management & Agile'
            RequiredInputs = $RequiredInputs.Count
            ChecklistItems = $Checklist.Count
            CloneCommand = "git clone $RepoUrl $TargetDir"
        } | Format-List
    }
    'Checklist' {
        for ($i = 0; $i -lt $Checklist.Count; $i++) {
            Write-Output ("{0}. [ ] {1}" -f ($i + 1), $Checklist[$i])
        }
    }
    'Template' {
        $outPath = if ($Path) { $Path } else { "$SkillSlug-input.json" }
        $tpl = [ordered]@{}
        foreach ($item in $RequiredInputs) { $tpl[$item.Field] = '' }
        $tpl | ConvertTo-Json -Depth 4 | Set-Content -Path $outPath -Encoding UTF8
        Write-Output "Created template at $outPath"
    }
    'Validate' {
        if (-not $Path -or -not (Test-Path $Path)) { throw "Provide an existing JSON file via -Path." }
        $payload = Get-Content -Path $Path -Raw -Encoding UTF8 | ConvertFrom-Json
        $missing = @()
        $present = @()
        foreach ($item in $RequiredInputs) {
            $f = $item.Field
            $val = $payload.$f
            if ($null -eq $val -or [string]::IsNullOrWhiteSpace([string]$val)) { $missing += $f } else { $present += $f }
        }
        [PSCustomObject]@{ Skill = $SkillSlug; Ready = ($missing.Count -eq 0); Present = $present; Missing = $missing } | ConvertTo-Json -Depth 4
        if ($missing.Count -gt 0) { exit 2 }
    }
    'InstallLocal' {
        git clone $RepoUrl $TargetDir
    }
}
