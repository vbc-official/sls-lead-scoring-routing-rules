<#
.SYNOPSIS
PowerShell runner for standalone skill repository sls-lead-scoring-routing-rules.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/sls-lead-scoring-routing-rules'
)

$ErrorActionPreference = 'Stop'
$SkillId = '184'
$SkillSlug = 'sls-lead-scoring-routing-rules'
$RepoUrl = 'https://github.com/vbc-official/sls-lead-scoring-routing-rules.git'

$RequiredInputs = @(
    @{ Field = 'Tiêu chí ICP của doanh nghiệp'; Detail = 'Các thuộc tính hồ sơ quan trọng: chức danh, quy mô công ty, ngành nghề, ngân sách dự kiến.' },
    @{ Field = 'Các điểm chạm tương tác số'; Detail = 'Hành vi trên web/app: xem trang giá, tải tài liệu, tham dự webinar, điền form tư vấn, mở email.' },
    @{ Field = 'Cơ cấu đội ngũ Sales'; Detail = 'Số lượng SDR/Sales, phân chia theo khu vực địa lý, ngành hàng, ngôn ngữ hoặc cấp bậc kinh nghiệm.' },
    @{ Field = 'Công cụ CRM/Marketing Automation'; Detail = 'Hệ thống đang dùng để lưu trữ và kích hoạt luồng chia số tự động.' }
)
$Checklist = @(
    'Bảng quy tắc chấm điểm Lead 2 chiều (Fit Score, Intent Score, Negative Score, Decay Rule).',
    'Ma trận phân loại ngưỡng MQL / SQL và quy trình xử lý Fast-track.',
    'Sơ đồ luồng chia số tự động (Routing Logic) kèm cơ chế thu hồi khi quá hạn SLA.',
    'Tài liệu SLA cam kết hai chiều giữa Marketing và Sales (Smarketing SLA).'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Thiết lập bộ quy tắc chấm điểm Lead (Lead Scoring) và chia số tự động'
            Category = 'Bán hàng B2B/B2C, CRM & Chăm sóc Khách hàng'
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
